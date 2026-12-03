from uuid import UUID

from pydantic import BaseModel, EmailStr


class AdminMeOut(BaseModel):
    is_platform_admin: bool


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
