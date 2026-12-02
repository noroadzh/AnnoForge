from uuid import UUID

from fastapi import APIRouter, Query

from app.api.schemas.audit import AuditEventOut
from app.core.deps import CurrentUser, DbSession
from app.services.audit_service import AuditService

router = APIRouter(tags=["audit"])


@router.get("/projects/{project_id}/audit-events", response_model=list[AuditEventOut])
async def list_audit_events(
    project_id: UUID,
    db: DbSession,
    user: CurrentUser,
    limit: int = Query(default=100, ge=1, le=500),
) -> list[AuditEventOut]:
    rows = await AuditService(db).list_for_project(user, project_id, limit=limit)
    return [
        AuditEventOut(
            id=event.id,
            created_at=event.created_at,
            actor_id=event.actor_id,
            actor_email=email,
            project_id=event.project_id,
            action=event.action,
            resource_type=event.resource_type,
            resource_id=event.resource_id,
            meta_json=event.meta_json or {},
        )
        for event, email in rows
    ]
