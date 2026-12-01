from uuid import UUID

from sqlalchemy.ext.asyncio import AsyncSession

from app.core.errors import AppError
from app.db.models import PreLabelJob, User
from app.repositories.prelabel_repo import PreLabelRepository
from app.repositories.task_repo import TaskRepository
from app.services.project_service import ProjectService
from workers.tasks_prelabel import run_prelabel_job


class PreLabelService:
    def __init__(self, db: AsyncSession) -> None:
        self.db = db
        self.jobs = PreLabelRepository(db)
        self.projects = ProjectService(db)
        self.tasks = TaskRepository(db)

    async def create(
        self,
        user: User,
        project_id: UUID,
        *,
        model: str,
        task_ids: list[UUID],
        params: dict,
    ) -> PreLabelJob:
        await self.projects.require_role(user, project_id, "annotator")
        if not task_ids:
            raise AppError("VALIDATION_ERROR", "task_ids required", status_code=422)
        for tid in task_ids:
            task = await self.tasks.get(tid)
            if task is None or task.project_id != project_id:
                raise AppError("VALIDATION_ERROR", f"Invalid task_id {tid}", status_code=422)

        job = PreLabelJob(
            project_id=project_id,
            model=model,
            params_json=params,
            task_ids=[str(t) for t in task_ids],
            status="queued",
            progress=0,
            created_by=user.id,
        )
        await self.jobs.add(job)
        await self.db.commit()
        await self.db.refresh(job)
        # Use .delay so Celery eager mode runs inline (send_task ignores eager).
        run_prelabel_job.delay(str(job.id))
        return job

    async def get(self, user: User, job_id: UUID) -> PreLabelJob:
        job = await self.jobs.get(job_id)
        if job is None:
            raise AppError("NOT_FOUND", "Job not found", status_code=404)
        await self.projects.get_accessible(user, job.project_id)
        return job

    async def retry(self, user: User, job_id: UUID) -> PreLabelJob:
        job = await self.get(user, job_id)
        await self.projects.require_role(user, job.project_id, "annotator")
        if job.status not in {"failed", "succeeded"}:
            raise AppError("JOB_FAILED", "Job not in retryable state", status_code=409)
        job.status = "queued"
        job.progress = 0
        job.error = None
        await self.db.commit()
        await self.db.refresh(job)
        run_prelabel_job.delay(str(job.id))
        return job
