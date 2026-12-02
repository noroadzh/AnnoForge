from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.db.models import Annotation, Task


class TaskRepository:
    def __init__(self, db: AsyncSession) -> None:
        self.db = db

    async def add(self, task: Task) -> Task:
        self.db.add(task)
        await self.db.flush()
        return task

    async def list_by_project(
        self,
        project_id: UUID,
        *,
        status: str | None = None,
        assignee_id: UUID | None = None,
    ) -> list[Task]:
        stmt = select(Task).where(Task.project_id == project_id)
        if status:
            stmt = stmt.where(Task.status == status)
        if assignee_id is not None:
            stmt = stmt.where(Task.assignee_id == assignee_id)
        stmt = stmt.order_by(Task.created_at.desc())
        result = await self.db.execute(stmt)
        return list(result.scalars().all())

    async def list_assigned_to(
        self, user_id: UUID, *, status: str | None = None
    ) -> list[Task]:
        stmt = select(Task).where(Task.assignee_id == user_id)
        if status:
            stmt = stmt.where(Task.status == status)
        stmt = stmt.order_by(Task.created_at.desc())
        result = await self.db.execute(stmt)
        return list(result.scalars().all())

    async def get(self, task_id: UUID) -> Task | None:
        return await self.db.get(Task, task_id)

    async def get_with_annotations(self, task_id: UUID) -> Task | None:
        stmt = select(Task).where(Task.id == task_id).options(selectinload(Task.annotations))
        result = await self.db.execute(stmt)
        return result.scalar_one_or_none()

    async def replace_annotations(self, task: Task, annotations: list[Annotation]) -> Task:
        # Mutate relationship collection so delete-orphan stays consistent.
        task.annotations.clear()
        for ann in annotations:
            task.annotations.append(ann)
        task.annotation_version += 1
        await self.db.flush()
        return task
