from uuid import UUID

from pydantic import BaseModel, EmailStr, Field


class MemberAdd(BaseModel):
    email: EmailStr
    role: str = Field(default="annotator")


class MemberRoleUpdate(BaseModel):
    role: str


class MemberOut(BaseModel):
    user_id: UUID
    email: str
    role: str
