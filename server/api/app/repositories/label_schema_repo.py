from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.models import LabelSchema


class LabelSchemaRepository:
    def __init__(self, db: AsyncSession) -> None:
        self.db = db

    async def get_by_project(self, project_id: UUID) -> LabelSchema | None:
        result = await self.db.execute(select(LabelSchema).where(LabelSchema.project_id == project_id))
        return result.scalar_one_or_none()

    async def upsert(self, project_id: UUID, definition: dict) -> LabelSchema:
        row = await self.get_by_project(project_id)
        if row is None:
            row = LabelSchema(project_id=project_id, version=1, definition_json=definition)
            self.db.add(row)
        else:
            row.definition_json = definition
            row.version += 1
        await self.db.flush()
        return row
