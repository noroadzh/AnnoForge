from uuid import UUID

from fastapi import APIRouter

from app.core.deps import CurrentUser, DbSession
from app.repositories.task_repo import TaskRepository
from app.services.project_service import ProjectService

router = APIRouter(tags=["export"])


@router.get("/projects/{project_id}/export/annotations")
async def export_annotations(project_id: UUID, db: DbSession, user: CurrentUser) -> dict:
    await ProjectService(db).require_role(user, project_id, "viewer")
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
    return {"project_id": str(project_id), "tasks": out_tasks}
