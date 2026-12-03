import asyncio
from uuid import UUID

import httpx

from app.core.settings import get_settings
from app.db.models import Annotation, PreLabelJob, Task
from app.db.session import get_session_factory, reset_engine
from app.repositories.task_repo import TaskRepository
from app.services.media_service import MediaService
from app.services.prelabel_infer_input import (
    build_infer_input,
    resolve_video_frame_times,
    stamp_payload_t,
)
from workers.celery_app import celery_app


async def _run_job(job_id: UUID) -> None:
    settings = get_settings()
    # Fresh engine for this event loop (Celery worker / eager thread)
    reset_engine()
    factory = get_session_factory()
    async with factory() as db:
        job = await db.get(PreLabelJob, job_id)
        if job is None:
            return
        job.status = "running"
        job.progress = 0
        job.error = None
        await db.commit()

        task_ids = [UUID(str(t)) for t in (job.task_ids or [])]
        total = max(len(task_ids), 1)
        media = MediaService(settings)
        try:
            async with httpx.AsyncClient(base_url=settings.ml_base_url, timeout=60.0) as client:
                for idx, task_id in enumerate(task_ids):
                    task = await db.get(Task, task_id)
                    if task is None or task.project_id != job.project_id:
                        raise RuntimeError(f"task {task_id} not found in project")

                    media_bytes: bytes | None = None
                    if task.modality not in {"text", "llm_preference"}:
                        try:
                            data, _content_type = media.read_bytes(
                                task.media_key,
                                media_bucket=task.media_bucket or "",
                            )
                        except FileNotFoundError as exc:
                            raise RuntimeError(
                                f"media not found for task {task_id}: {task.media_key}"
                            ) from exc
                        if len(data) > settings.prelabel_max_image_bytes:
                            raise RuntimeError(
                                f"media too large for task {task_id}: "
                                f"{len(data)} > {settings.prelabel_max_image_bytes}"
                            )
                        media_bytes = data
                    job_params = job.params_json if isinstance(job.params_json, dict) else {}
                    times = (
                        resolve_video_frame_times(job_params)
                        if task.modality == "video"
                        else None
                    )
                    frame_times: list[float | None]
                    if times:
                        frame_times = list(times)
                    else:
                        frame_times = [None]

                    loaded = await TaskRepository(db).get_with_annotations(task_id)
                    assert loaded is not None
                    # Keep existing human annotations; append model candidates
                    keep = [a for a in loaded.annotations if a.source != "model"]
                    new_rows = list(keep)

                    for frame_time in frame_times:
                        try:
                            infer_input = build_infer_input(
                                task_id=str(task.id),
                                modality=task.modality,
                                media_key=task.media_key or "",
                                meta=task.meta_json
                                if isinstance(task.meta_json, dict)
                                else {},
                                media_bytes=media_bytes,
                                frame_time=frame_time,
                            )
                        except ValueError as exc:
                            raise RuntimeError(str(exc)) from exc

                        resp = await client.post(
                            "/v1/infer",
                            json={
                                "model": job.model,
                                "inputs": [infer_input],
                                "params": job_params,
                            },
                        )
                        resp.raise_for_status()
                        payload = resp.json()
                        anns = payload.get("annotations") or []
                        for item in anns:
                            raw_payload = item.get("payload") or {}
                            if not isinstance(raw_payload, dict):
                                raw_payload = {}
                            if task.modality == "video" and frame_time is not None:
                                geom = item.get("ann_type") in {
                                    "bbox",
                                    "polygon",
                                    "segmentation",
                                }
                                if geom:
                                    raw_payload = stamp_payload_t(raw_payload, frame_time)
                            new_rows.append(
                                Annotation(
                                    task_id=loaded.id,
                                    label_id=item.get("label_id") or "",
                                    ann_type=item["ann_type"],
                                    payload_json=raw_payload,
                                    source=item.get("source") or "model",
                                    model_name=item.get("model_name") or job.model,
                                    status=item.get("status") or "candidate",
                                )
                            )
                    await TaskRepository(db).replace_annotations(loaded, new_rows)
                    if loaded.status in {"ready", "in_progress", "prelabeled"}:
                        loaded.status = "prelabeled"
                    job.progress = int(((idx + 1) / total) * 100)
                    await db.commit()
                    from app.realtime.bus import emit_project_event

                    await emit_project_event(
                        job.project_id,
                        {
                            "type": "prelabel.progress",
                            "job_id": str(job.id),
                            "status": "running",
                            "progress": job.progress,
                            "task_id": str(task_id),
                        },
                    )

            job = await db.get(PreLabelJob, job_id)
            assert job is not None
            job.status = "succeeded"
            job.progress = 100
            await db.commit()
            from app.realtime.bus import emit_project_event

            await emit_project_event(
                job.project_id,
                {"type": "prelabel.done", "job_id": str(job.id), "status": "succeeded"},
            )
        except Exception as exc:  # noqa: BLE001 - persist failure on job
            await db.rollback()
            async with factory() as db2:
                job = await db2.get(PreLabelJob, job_id)
                if job:
                    job.status = "failed"
                    job.error = str(exc)[:2000]
                    try:
                        from app.services.audit_service import AuditService

                        await AuditService(db2).record(
                            actor_id=None,
                            action="prelabel.fail",
                            project_id=job.project_id,
                            resource_type="prelabel_job",
                            resource_id=job.id,
                            meta={
                                "job_id": str(job.id),
                                "task_ids": job.task_ids,
                                "error": job.error[:500],
                            },
                        )
                    except Exception:  # noqa: BLE001
                        pass
                    await db2.commit()
                    from app.realtime.bus import emit_project_event

                    await emit_project_event(
                        job.project_id,
                        {
                            "type": "prelabel.done",
                            "job_id": str(job.id),
                            "status": "failed",
                            "error": job.error,
                        },
                    )
            raise


def _run_async(coro) -> None:
    """Run coroutine from sync Celery; safe under pytest-asyncio eager mode."""
    try:
        asyncio.get_running_loop()
    except RuntimeError:
        asyncio.run(coro)
        return
    # Eager mode may already be inside an event loop — use a worker thread.
    import concurrent.futures

    with concurrent.futures.ThreadPoolExecutor(max_workers=1) as pool:
        pool.submit(lambda: asyncio.run(coro)).result()


@celery_app.task(name="prelabel.run_job")
def run_prelabel_job(job_id: str) -> None:
    _run_async(_run_job(UUID(job_id)))
