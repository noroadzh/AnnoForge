from __future__ import annotations

from typing import Any
from uuid import UUID

from sqlalchemy.ext.asyncio import AsyncSession

from app.db.models.audit_event import AuditEvent


class AuditService:
    def __init__(self, db: AsyncSession) -> None:
        self.db = db

    async def record(
        self,
        *,
        actor_id: UUID,
        action: str,
        project_id: UUID | None = None,
        resource_type: str = "project",
        resource_id: UUID | None = None,
        meta: dict[str, Any] | None = None,
    ) -> AuditEvent:
        event = AuditEvent(
            actor_id=actor_id,
            project_id=project_id,
            action=action,
            resource_type=resource_type,
            resource_id=resource_id or project_id,
            meta_json=meta or {},
        )
        self.db.add(event)
        await self.db.flush()
        return event
