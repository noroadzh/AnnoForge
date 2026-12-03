from fastapi import APIRouter, Query
from sqlalchemy import select
from uuid import UUID

from app.api.schemas.admin import (
    AdminAuditEventOut,
    AdminMeOut,
    AdminProjectOut,
    AdminUserDisableIn,
    AdminUserOut,
    SystemLogOut,
)
from app.core.deps import AppSettings, CurrentUser, DbSession
from app.core.errors import AppError
from app.db.models import Project, User
from app.services.audit_service import AuditService
from app.services.platform_admin import is_platform_admin, require_platform_admin
from app.services.system_log_service import SystemLogService

router = APIRouter(prefix="/admin", tags=["admin"])


@router.get("/me", response_model=AdminMeOut)
async def admin_me(user: CurrentUser, settings: AppSettings) -> AdminMeOut:
    return AdminMeOut(is_platform_admin=is_platform_admin(user, settings))


@router.get("/users", response_model=list[AdminUserOut])
async def list_users(db: DbSession, user: CurrentUser, settings: AppSettings) -> list[AdminUserOut]:
    require_platform_admin(user, settings)
    rows = (await db.execute(select(User).order_by(User.email))).scalars().all()
    return [
        AdminUserOut(
            id=u.id, email=u.email, display_name=u.display_name, is_active=u.is_active
        )
        for u in rows
    ]


@router.patch("/users/{user_id}", response_model=AdminUserOut)
async def set_user_active(
    user_id: UUID,
    body: AdminUserDisableIn,
    db: DbSession,
    user: CurrentUser,
    settings: AppSettings,
) -> AdminUserOut:
    require_platform_admin(user, settings)
    target = await db.get(User, user_id)
    if target is None:
        raise AppError("NOT_FOUND", "User not found", status_code=404)
    if target.id == user.id and not body.is_active:
        raise AppError("VALIDATION_ERROR", "Cannot disable yourself", status_code=422)
    target.is_active = body.is_active
    await AuditService(db).record(
        actor_id=user.id,
        action="user.enable" if body.is_active else "user.disable",
        resource_type="user",
        resource_id=target.id,
        meta={"email": target.email, "is_active": body.is_active},
    )
    await db.commit()
    await db.refresh(target)
    return AdminUserOut(
        id=target.id,
        email=target.email,
        display_name=target.display_name,
        is_active=target.is_active,
    )


@router.get("/projects", response_model=list[AdminProjectOut])
async def list_projects(
    db: DbSession, user: CurrentUser, settings: AppSettings
) -> list[AdminProjectOut]:
    require_platform_admin(user, settings)
    rows = (await db.execute(select(Project).order_by(Project.name))).scalars().all()
    return [AdminProjectOut(id=p.id, name=p.name, status=p.status) for p in rows]


@router.get("/system-logs", response_model=list[SystemLogOut])
async def list_system_logs(
    db: DbSession,
    user: CurrentUser,
    settings: AppSettings,
    level: str | None = None,
    q: str | None = None,
    limit: int = Query(default=100, ge=1, le=500),
) -> list[SystemLogOut]:
    require_platform_admin(user, settings)
    rows = await SystemLogService(db).list_logs(level=level, q=q, limit=limit)
    return [
        SystemLogOut(
            id=r.id,
            created_at=r.created_at,
            level=r.level,
            logger_name=r.logger_name,
            message=r.message,
            service=r.service,
            request_id=r.request_id,
            extra_json=r.extra_json or {},
        )
        for r in rows
    ]


@router.get("/audit-events", response_model=list[AdminAuditEventOut])
async def list_admin_audit_events(
    db: DbSession,
    user: CurrentUser,
    settings: AppSettings,
    limit: int = Query(default=100, ge=1, le=500),
) -> list[AdminAuditEventOut]:
    require_platform_admin(user, settings)
    rows = await AuditService(db).list_global(limit=limit)
    return [
        AdminAuditEventOut(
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
