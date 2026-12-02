from uuid import UUID

from fastapi import APIRouter
from fastapi.responses import Response

from app.core.deps import CurrentUser, DbSession
from app.repositories.label_schema_repo import LabelSchemaRepository
from app.repositories.task_repo import TaskRepository
from app.services.audit_service import AuditService
from app.services.coco_export import build_coco_document
from app.services.project_service import ProjectService
from app.services.preference_export import build_preference_document
from app.services.voc_export import build_voc_document, build_voc_zip_bytes
from app.services.yolo_export import build_yolo_document, build_yolo_zip_bytes

router = APIRouter(tags=["export"])


async def _load_export_tasks(db: DbSession, project_id: UUID) -> list[dict]:
    tasks = await TaskRepository(db).list_by_project(project_id)
    out_tasks = []
    for t in tasks:
        loaded = await TaskRepository(db).get_with_annotations(t.id)
        assert loaded is not None
        out_tasks.append(
            {
                "id": str(loaded.id),
                "modality": loaded.modality,
                "status": loaded.status,
                "media_key": loaded.media_key,
                "meta_json": loaded.meta_json or {},
                "annotation_version": loaded.annotation_version,
                "annotations": [
                    {
                        "id": str(a.id),
                        "label_id": a.label_id,
                        "ann_type": a.ann_type,
                        "payload": a.payload_json,
                        "source": a.source,
                        "model_name": a.model_name,
                        "status": a.status,
                    }
                    for a in loaded.annotations
                ],
            }
        )
    return out_tasks


@router.get("/projects/{project_id}/export/annotations")
async def export_annotations(project_id: UUID, db: DbSession, user: CurrentUser) -> dict:
    await ProjectService(db).require_role(user, project_id, "viewer")
    out_tasks = await _load_export_tasks(db, project_id)
    await AuditService(db).record(
        actor_id=user.id,
        action="export.annotations",
        project_id=project_id,
        meta={"task_count": len(out_tasks)},
    )
    await db.commit()
    return {"project_id": str(project_id), "tasks": out_tasks}


@router.get("/projects/{project_id}/export/coco")
async def export_coco(project_id: UUID, db: DbSession, user: CurrentUser) -> dict:
    await ProjectService(db).require_role(user, project_id, "viewer")
    out_tasks = await _load_export_tasks(db, project_id)
    schema = await LabelSchemaRepository(db).get_by_project(project_id)
    labels = None
    if schema and isinstance(schema.definition_json, dict):
        raw = schema.definition_json.get("labels")
        if isinstance(raw, list):
            labels = [x for x in raw if isinstance(x, dict)]
    doc = build_coco_document(str(project_id), out_tasks, labels)
    await AuditService(db).record(
        actor_id=user.id,
        action="export.coco",
        project_id=project_id,
        meta={
            "image_count": len(doc.get("images") or []),
            "annotation_count": len(doc.get("annotations") or []),
        },
    )
    await db.commit()
    return doc


async def _yolo_labels_and_doc(
    db: DbSession, project_id: UUID
) -> tuple[list[dict] | None, dict]:
    out_tasks = await _load_export_tasks(db, project_id)
    schema = await LabelSchemaRepository(db).get_by_project(project_id)
    labels = None
    if schema and isinstance(schema.definition_json, dict):
        raw = schema.definition_json.get("labels")
        if isinstance(raw, list):
            labels = [x for x in raw if isinstance(x, dict)]
    return labels, build_yolo_document(str(project_id), out_tasks, labels)


@router.get("/projects/{project_id}/export/yolo")
async def export_yolo(project_id: UUID, db: DbSession, user: CurrentUser) -> dict:
    await ProjectService(db).require_role(user, project_id, "viewer")
    _labels, doc = await _yolo_labels_and_doc(db, project_id)
    await AuditService(db).record(
        actor_id=user.id,
        action="export.yolo",
        project_id=project_id,
        meta={
            "image_count": len(doc.get("images") or []),
            "class_count": len(doc.get("classes") or []),
        },
    )
    await db.commit()
    return doc


@router.get("/projects/{project_id}/export/yolo.zip")
async def export_yolo_zip(project_id: UUID, db: DbSession, user: CurrentUser) -> Response:
    await ProjectService(db).require_role(user, project_id, "viewer")
    _labels, doc = await _yolo_labels_and_doc(db, project_id)
    payload = build_yolo_zip_bytes(doc)
    await AuditService(db).record(
        actor_id=user.id,
        action="export.yolo_zip",
        project_id=project_id,
        meta={
            "image_count": len(doc.get("images") or []),
            "class_count": len(doc.get("classes") or []),
            "bytes": len(payload),
        },
    )
    await db.commit()
    return Response(
        content=payload,
        media_type="application/zip",
        headers={
            "Content-Disposition": f'attachment; filename="project-{project_id}-yolo.zip"'
        },
    )


@router.get("/projects/{project_id}/export/preferences")
async def export_preferences(project_id: UUID, db: DbSession, user: CurrentUser) -> dict:
    await ProjectService(db).require_role(user, project_id, "viewer")
    out_tasks = await _load_export_tasks(db, project_id)
    doc = build_preference_document(str(project_id), out_tasks)
    await AuditService(db).record(
        actor_id=user.id,
        action="export.preferences",
        project_id=project_id,
        meta={"item_count": len(doc.get("items") or [])},
    )
    await db.commit()
    return doc


@router.get("/projects/{project_id}/export/voc.zip")
async def export_voc_zip(project_id: UUID, db: DbSession, user: CurrentUser) -> Response:
    await ProjectService(db).require_role(user, project_id, "viewer")
    out_tasks = await _load_export_tasks(db, project_id)
    doc = build_voc_document(str(project_id), out_tasks)
    payload = build_voc_zip_bytes(doc)
    await AuditService(db).record(
        actor_id=user.id,
        action="export.voc_zip",
        project_id=project_id,
        meta={
            "image_count": len(doc.get("images") or []),
            "bytes": len(payload),
        },
    )
    await db.commit()
    return Response(
        content=payload,
        media_type="application/zip",
        headers={
            "Content-Disposition": f'attachment; filename="project-{project_id}-voc.zip"'
        },
    )
