import zipfile
from uuid import UUID

from fastapi import APIRouter, File, Form, UploadFile
from fastapi.responses import Response

from app.api.schemas.media import ZipImportOut
from app.api.schemas.task import TaskOut
from app.core.deps import AppSettings, CurrentUser, DbSession
from app.core.errors import AppError
from app.services.image_dims import meta_with_dims
from app.services.media_service import MediaService
from app.services.project_service import ProjectService
from app.services.task_service import TaskService
from app.services.zip_import import extract_media_members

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
    meta = meta_with_dims(
        {"filename": file.filename or "", "content_type": file.content_type or ""},
        data,
    )
    task = await TaskService(db).create(
        user,
        project_id,
        modality=modality,
        media_key=key,
        media_bucket=bucket,
        meta=meta,
    )
    return TaskOut.model_validate(task)


@router.post("/projects/{project_id}/media/import-zip", response_model=ZipImportOut)
async def import_zip_media(
    project_id: UUID,
    db: DbSession,
    user: CurrentUser,
    settings: AppSettings,
    file: UploadFile = File(...),
) -> ZipImportOut:
    await ProjectService(db).require_role(user, project_id, "annotator")
    data = await file.read()
    try:
        members, skipped = extract_media_members(data)
    except zipfile.BadZipFile as exc:
        raise AppError("VALIDATION_ERROR", "Invalid zip archive", status_code=422) from exc
    except ValueError as exc:
        raise AppError("VALIDATION_ERROR", str(exc), status_code=422) from exc

    media = MediaService(settings)
    tasks = TaskService(db)
    created: list[TaskOut] = []
    for member in members:
        bucket, key = media.store_bytes(
            project_id=str(project_id),
            filename=member.filename,
            data=member.data,
        )
        meta = meta_with_dims(
            {"filename": member.filename, "content_type": "", "from_zip": True},
            member.data,
        )
        task = await tasks.create(
            user,
            project_id,
            modality=member.modality,
            media_key=key,
            media_bucket=bucket,
            meta=meta,
        )
        created.append(TaskOut.model_validate(task))
    return ZipImportOut(created=created, skipped=skipped)


@router.get("/tasks/{task_id}/media")
async def get_task_media(
    task_id: UUID,
    db: DbSession,
    user: CurrentUser,
    settings: AppSettings,
) -> Response:
    task = await TaskService(db).get(user, task_id)
    if not task.media_key:
        raise AppError("NOT_FOUND", "Task has no media", status_code=404)
    try:
        data, content_type = MediaService(settings).read_bytes(
            task.media_key,
            media_bucket=task.media_bucket or "",
        )
    except FileNotFoundError as exc:
        raise AppError("NOT_FOUND", "Media object not found", status_code=404) from exc
    meta = task.meta_json or {}
    declared = meta.get("content_type")
    if isinstance(declared, str) and declared:
        content_type = declared
    return Response(content=data, media_type=content_type)
