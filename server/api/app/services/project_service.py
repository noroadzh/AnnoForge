from uuid import UUID

from sqlalchemy.ext.asyncio import AsyncSession

from app.core.errors import AppError
from app.db.models import Membership, Project, User
from app.repositories.project_repo import ProjectRepository


class ProjectService:
    def __init__(self, db: AsyncSession) -> None:
        self.db = db
        self.projects = ProjectRepository(db)

    async def create(self, user: User, *, name: str, description: str) -> Project:
        project = Project(name=name, description=description, created_by=user.id)
        membership = Membership(project=project, user_id=user.id, role="admin")
        await self.projects.add(project, membership)
        await self.db.commit()
        await self.db.refresh(project)
        return project

    async def list_mine(self, user: User) -> list[Project]:
        return await self.projects.list_for_user(user.id)

    async def get_accessible(self, user: User, project_id: UUID) -> Project:
        project = await self.projects.get(project_id)
        if project is None:
            raise AppError("NOT_FOUND", "Project not found", status_code=404)
        membership = await self.projects.get_membership(project_id, user.id)
        if membership is None:
            raise AppError("FORBIDDEN", "No access to project", status_code=403)
        return project
