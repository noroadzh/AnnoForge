from uuid import UUID

from sqlalchemy.ext.asyncio import AsyncSession

from app.core.errors import AppError
from app.db.models import LabelSchema, User
from app.repositories.label_schema_repo import LabelSchemaRepository
from app.services.project_service import ProjectService


class LabelSchemaService:
    def __init__(self, db: AsyncSession) -> None:
        self.db = db
        self.repo = LabelSchemaRepository(db)
        self.projects = ProjectService(db)

    async def get(self, user: User, project_id: UUID) -> LabelSchema:
        await self.projects.get_accessible(user, project_id)
        row = await self.repo.get_by_project(project_id)
        if row is None:
            raise AppError("NOT_FOUND", "Label schema not set", status_code=404)
        return row

    async def put(self, user: User, project_id: UUID, definition: dict) -> LabelSchema:
        await self.projects.require_role(user, project_id, "admin")
        row = await self.repo.upsert(project_id, definition)
        await self.db.commit()
        await self.db.refresh(row)
        return row
