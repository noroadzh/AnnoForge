from typing import Any
from uuid import UUID, uuid4

from sqlalchemy.ext.asyncio import AsyncSession

from app.core.errors import AppError
from app.db.models import Annotation, Task, User
from app.repositories.task_repo import TaskRepository
from app.services.project_service import ProjectService


class TaskService:
    def __init__(self, db: AsyncSession) -> None:
        self.db = db
        self.tasks = TaskRepository(db)
        self.projects = ProjectService(db)

    async def create(
        self,
        user: User,
        project_id: UUID,
        *,
        modality: str,
        media_key: str,
        media_bucket: str,
        meta: dict[str, Any],
    ) -> Task:
        await self.projects.require_role(user, project_id, "annotator")
        task = Task(
            project_id=project_id,
            modality=modality,
            media_key=media_key,
            media_bucket=media_bucket,
            meta_json=meta,
            status="ready",
        )
        await self.tasks.add(task)
        await self.db.commit()
        await self.db.refresh(task)
        return task

    ALLOWED_STATUSES = frozenset(
        {"ready", "in_progress", "prelabeled", "submitted", "accepted", "rejected"}
    )

    async def list_for_project(
        self, user: User, project_id: UUID, *, status: str | None = None
    ) -> list[Task]:
        await self.projects.get_accessible(user, project_id)
        if status and status not in self.ALLOWED_STATUSES:
            raise AppError("VALIDATION_ERROR", f"Invalid status filter: {status}", status_code=422)
        return await self.tasks.list_by_project(project_id, status=status)

    async def get(self, user: User, task_id: UUID) -> Task:
        task = await self.tasks.get(task_id)
        if task is None:
            raise AppError("NOT_FOUND", "Task not found", status_code=404)
        await self.projects.get_accessible(user, task.project_id)
        return task

    REVIEW_STATUSES = frozenset({"accepted", "rejected"})

    async def update_status(self, user: User, task_id: UUID, *, status: str) -> Task:
        if status not in self.ALLOWED_STATUSES:
            raise AppError("VALIDATION_ERROR", f"Invalid status: {status}", status_code=422)
        task = await self.get(user, task_id)
        if status in self.REVIEW_STATUSES:
            await self.projects.require_role(user, task.project_id, "admin")
        else:
            await self.projects.require_role(user, task.project_id, "annotator")
        task.status = status
        await self.db.commit()
        await self.db.refresh(task)
        from app.realtime.bus import emit_project_event

        await emit_project_event(
            task.project_id,
            {
                "type": "task.updated",
                "task_id": str(task.id),
                "status": task.status,
            },
        )
        return task

    async def accept_prelabel(
        self, user: User, task_id: UUID, *, annotation_ids: list[UUID] | None = None
    ) -> tuple[Task, list[Annotation]]:
        task = await self.tasks.get_with_annotations(task_id)
        if task is None:
            raise AppError("NOT_FOUND", "Task not found", status_code=404)
        await self.projects.require_role(user, task.project_id, "annotator")

        id_set = set(annotation_ids) if annotation_ids else None
        changed = False
        for ann in task.annotations:
            if ann.status != "candidate":
                continue
            if id_set is not None and ann.id not in id_set:
                continue
            ann.status = "draft"
            ann.source = "human"
            changed = True
        if not changed:
            raise AppError("VALIDATION_ERROR", "No candidate annotations to accept", status_code=422)
        task.annotation_version += 1
        await self.db.commit()
        refreshed = await self.tasks.get_with_annotations(task_id)
        assert refreshed is not None
        return refreshed, list(refreshed.annotations)

    async def discard_prelabel(
        self, user: User, task_id: UUID, *, annotation_ids: list[UUID] | None = None
    ) -> tuple[Task, list[Annotation]]:
        task = await self.tasks.get_with_annotations(task_id)
        if task is None:
            raise AppError("NOT_FOUND", "Task not found", status_code=404)
        await self.projects.require_role(user, task.project_id, "annotator")

        id_set = set(annotation_ids) if annotation_ids else None
        to_remove = [
            ann
            for ann in list(task.annotations)
            if ann.status == "candidate" and (id_set is None or ann.id in id_set)
        ]
        if not to_remove:
            raise AppError(
                "VALIDATION_ERROR",
                "No candidate annotations to discard",
                status_code=422,
            )
        for ann in to_remove:
            task.annotations.remove(ann)
        task.annotation_version += 1
        await self.db.commit()
        refreshed = await self.tasks.get_with_annotations(task_id)
        assert refreshed is not None
        return refreshed, list(refreshed.annotations)

    async def get_annotations(self, user: User, task_id: UUID) -> tuple[Task, list[Annotation]]:
        task = await self.tasks.get_with_annotations(task_id)
        if task is None:
            raise AppError("NOT_FOUND", "Task not found", status_code=404)
        await self.projects.get_accessible(user, task.project_id)
        return task, list(task.annotations)

    async def replace_annotations(
        self,
        user: User,
        task_id: UUID,
        *,
        version: int,
        items: list[dict[str, Any]],
    ) -> tuple[Task, list[Annotation]]:
        task = await self.tasks.get_with_annotations(task_id)
        if task is None:
            raise AppError("NOT_FOUND", "Task not found", status_code=404)
        await self.projects.require_role(user, task.project_id, "annotator")
        if version != task.annotation_version:
            raise AppError("VERSION_CONFLICT", "Annotation version conflict", status_code=409)

        new_rows: list[Annotation] = []
        for item in items:
            new_rows.append(
                Annotation(
                    id=item.get("id") or uuid4(),
                    task_id=task.id,
                    label_id=item.get("label_id") or "",
                    ann_type=item["ann_type"],
                    payload_json=item.get("payload") or {},
                    source=item.get("source") or "human",
                    model_name=item.get("model_name"),
                    status=item.get("status") or "draft",
                )
            )
        await self.tasks.replace_annotations(task, new_rows)
        await self.db.commit()
        refreshed = await self.tasks.get_with_annotations(task_id)
        assert refreshed is not None
        from app.realtime.bus import emit_project_event

        await emit_project_event(
            refreshed.project_id,
            {"type": "annotation.updated", "task_id": str(refreshed.id), "version": refreshed.annotation_version},
        )
        return refreshed, list(refreshed.annotations)
