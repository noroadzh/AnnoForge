from uuid import UUID

from pydantic import BaseModel, Field


class ProjectCreate(BaseModel):
    name: str = Field(min_length=1, max_length=200)
    description: str = ""


class ProjectOut(BaseModel):
    id: UUID
    name: str
    description: str
    status: str

    model_config = {"from_attributes": True}


class ProjectUpdate(BaseModel):
    status: str = Field(min_length=1, max_length=32)
