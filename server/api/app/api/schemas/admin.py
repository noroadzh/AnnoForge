from uuid import UUID

from pydantic import BaseModel, EmailStr


class AdminMeOut(BaseModel):
    is_platform_admin: bool


class SystemLogOut(BaseModel):
    id: UUID
    created_at: object
    level: str
    logger_name: str
    message: str
    service: str
    request_id: str | None = None
    extra_json: dict = {}


class AdminAuditEventOut(BaseModel):
    id: UUID
    created_at: object
    actor_id: UUID | None
    actor_email: str | None
    project_id: UUID | None
    action: str
    resource_type: str
    resource_id: UUID | None
    meta_json: dict = {}


class AdminUserOut(BaseModel):
    id: UUID
    email: EmailStr
    display_name: str
    is_active: bool


class AdminUserDisableIn(BaseModel):
    is_active: bool


class AdminProjectOut(BaseModel):
    id: UUID
    name: str
    status: str
