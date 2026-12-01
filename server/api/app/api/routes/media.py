from uuid import UUID

from fastapi import APIRouter, File, Form, UploadFile

from app.api.schemas.task import TaskOut
from app.core.deps import AppSettings, CurrentUser, DbSession
from app.services.media_service import MediaService
from app.services.project_service import ProjectService
from app.services.task_service import TaskService

router = APIRouter(tags=["media"])


@router.post("/projects/{project_id}/media/upload", response_model=TaskOut)
async def upload_media(
    project_id: UUID,
    db: DbSession,
    user: CurrentUser,
    settings: AppSettings,
    file: UploadFile = File(...),
    modality: str = Form(default="image"),
) -> TaskOut:
    await ProjectService(db).require_role(user, project_id, "annotator")
    data = await file.read()
    bucket, key = MediaService(settings).store_bytes(
        project_id=str(project_id),
        filename=file.filename or "upload.bin",
        data=data,
    )
    task = await TaskService(db).create(
        user,
        project_id,
        modality=modality,
        media_key=key,
        media_bucket=bucket,
        meta={"filename": file.filename or "", "content_type": file.content_type or ""},
    )
    return TaskOut.model_validate(task)
