from uuid import UUID

from fastapi import APIRouter

from app.api.schemas.prelabel import PreLabelCreate, PreLabelJobOut
from app.core.deps import CurrentUser, DbSession
from app.services.prelabel_service import PreLabelService

router = APIRouter(tags=["prelabel"])


@router.post("/projects/{project_id}/prelabel-jobs", response_model=PreLabelJobOut)
async def create_job(
    project_id: UUID,
    body: PreLabelCreate,
    db: DbSession,
    user: CurrentUser,
) -> PreLabelJobOut:
    job = await PreLabelService(db).create(
        user,
        project_id,
        model=body.model,
        task_ids=body.task_ids,
        params=body.params,
    )
    return PreLabelJobOut.model_validate(job)


@router.get("/prelabel-jobs/{job_id}", response_model=PreLabelJobOut)
async def get_job(job_id: UUID, db: DbSession, user: CurrentUser) -> PreLabelJobOut:
    job = await PreLabelService(db).get(user, job_id)
    return PreLabelJobOut.model_validate(job)


@router.post("/prelabel-jobs/{job_id}/retry", response_model=PreLabelJobOut)
async def retry_job(job_id: UUID, db: DbSession, user: CurrentUser) -> PreLabelJobOut:
    job = await PreLabelService(db).retry(user, job_id)
    return PreLabelJobOut.model_validate(job)
