from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.models import PreLabelJob


class PreLabelRepository:
    def __init__(self, db: AsyncSession) -> None:
        self.db = db

    async def add(self, job: PreLabelJob) -> PreLabelJob:
        self.db.add(job)
        await self.db.flush()
        return job

    async def get(self, job_id: UUID) -> PreLabelJob | None:
        return await self.db.get(PreLabelJob, job_id)

    async def list_by_project(self, project_id: UUID) -> list[PreLabelJob]:
        stmt = (
            select(PreLabelJob)
            .where(PreLabelJob.project_id == project_id)
            .order_by(PreLabelJob.created_at.desc())
        )
        result = await self.db.execute(stmt)
        return list(result.scalars().all())
