from __future__ import annotations

from collections import Counter
from uuid import UUID

from sqlalchemy.ext.asyncio import AsyncSession

from app.db.models import User
from app.repositories.task_repo import TaskRepository
from app.repositories.user_repo import UserRepository
from app.services.project_service import ProjectService


class ProjectStatsService:
    def __init__(self, db: AsyncSession) -> None:
        self.db = db
        self.tasks = TaskRepository(db)
        self.users = UserRepository(db)
        self.projects = ProjectService(db)

    async def for_project(self, user: User, project_id: UUID) -> dict:
        await self.projects.get_accessible(user, project_id)
        tasks = await self.tasks.list_by_project(project_id)
        by_status = Counter(t.status for t in tasks)
        assignee_counter: Counter[str | None] = Counter()
        for t in tasks:
            key = str(t.assignee_id) if t.assignee_id else None
            assignee_counter[key] += 1
        by_assignee = []
        for assignee_key, count in assignee_counter.most_common():
            email = None
            if assignee_key:
                u = await self.users.get_by_id(UUID(assignee_key))
                email = u.email if u else None
            by_assignee.append(
                {
                    "assignee_id": assignee_key,
                    "assignee_email": email,
                    "count": count,
                }
            )
        return {
            "project_id": str(project_id),
            "total": len(tasks),
            "by_status": dict(by_status),
            "by_assignee": by_assignee,
        }
