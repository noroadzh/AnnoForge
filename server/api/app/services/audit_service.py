from __future__ import annotations

from typing import Any
from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.models import User
from app.db.models.audit_event import AuditEvent
from app.repositories.user_repo import UserRepository


class AuditService:
    def __init__(self, db: AsyncSession) -> None:
        self.db = db
        self.users = UserRepository(db)

    async def record(
        self,
        *,
        actor_id: UUID | None,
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

    async def list_for_project(
        self, user: User, project_id: UUID, *, limit: int = 100
    ) -> list[tuple[AuditEvent, str | None]]:
        from app.services.project_service import ProjectService

        await ProjectService(self.db).require_role(user, project_id, "admin")
        capped = max(1, min(limit, 500))
        stmt = (
            select(AuditEvent)
            .where(AuditEvent.project_id == project_id)
            .order_by(AuditEvent.created_at.desc())
            .limit(capped)
        )
        rows = list((await self.db.execute(stmt)).scalars().all())
        out: list[tuple[AuditEvent, str | None]] = []
        for event in rows:
            email = None
            if event.actor_id is not None:
                actor = await self.users.get_by_id(event.actor_id)
                email = actor.email if actor else None
            out.append((event, email))
        return out

    async def list_global(self, *, limit: int = 100) -> list[tuple[AuditEvent, str | None]]:
        capped = max(1, min(limit, 500))
        stmt = select(AuditEvent).order_by(AuditEvent.created_at.desc()).limit(capped)
        rows = list((await self.db.execute(stmt)).scalars().all())
        out: list[tuple[AuditEvent, str | None]] = []
        for event in rows:
            email = None
            if event.actor_id is not None:
                actor = await self.users.get_by_id(event.actor_id)
                email = actor.email if actor else None
            out.append((event, email))
        return out
