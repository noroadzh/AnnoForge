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
        await self.projects.get_accessible(user, project_id)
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

    async def list_for_project(self, user: User, project_id: UUID) -> list[Task]:
        await self.projects.get_accessible(user, project_id)
        return await self.tasks.list_by_project(project_id)

    async def get(self, user: User, task_id: UUID) -> Task:
        task = await self.tasks.get(task_id)
        if task is None:
            raise AppError("NOT_FOUND", "Task not found", status_code=404)
        await self.projects.get_accessible(user, task.project_id)
        return task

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
        await self.projects.get_accessible(user, task.project_id)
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
        return refreshed, list(refreshed.annotations)
