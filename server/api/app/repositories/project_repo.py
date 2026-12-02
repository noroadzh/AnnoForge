from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.models import Membership, Project


class ProjectRepository:
    def __init__(self, db: AsyncSession) -> None:
        self.db = db

    async def add(self, project: Project, membership: Membership) -> Project:
        self.db.add(project)
        self.db.add(membership)
        await self.db.flush()
        return project

    async def list_for_user(
        self, user_id: UUID, *, status: str | None = None
    ) -> list[Project]:
        stmt = (
            select(Project)
            .join(Membership, Membership.project_id == Project.id)
            .where(Membership.user_id == user_id)
        )
        if status is None:
            stmt = stmt.where(Project.status != "archived")
        else:
            stmt = stmt.where(Project.status == status)
        stmt = stmt.order_by(Project.created_at.desc())
        result = await self.db.execute(stmt)
        return list(result.scalars().all())

    async def get(self, project_id: UUID) -> Project | None:
        return await self.db.get(Project, project_id)

    async def get_membership(self, project_id: UUID, user_id: UUID) -> Membership | None:
        stmt = select(Membership).where(
            Membership.project_id == project_id,
            Membership.user_id == user_id,
        )
        result = await self.db.execute(stmt)
        return result.scalar_one_or_none()

    async def list_memberships(self, project_id: UUID) -> list[Membership]:
        stmt = select(Membership).where(Membership.project_id == project_id)
        result = await self.db.execute(stmt)
        return list(result.scalars().all())

    async def add_membership(self, membership: Membership) -> Membership:
        self.db.add(membership)
        await self.db.flush()
        return membership

    async def delete_membership(self, membership: Membership) -> None:
        await self.db.delete(membership)
        await self.db.flush()

    async def delete_project(self, project: Project) -> None:
        await self.db.delete(project)
        await self.db.flush()
