from typing import Any
from uuid import UUID

from pydantic import BaseModel, Field


class PreLabelCreate(BaseModel):
    model: str = Field(min_length=1, max_length=128)
    task_ids: list[UUID]
    params: dict[str, Any] = Field(default_factory=dict)


class PreLabelJobOut(BaseModel):
    id: UUID
    project_id: UUID
    model: str
    task_ids: list
    status: str
    progress: int
    error: str | None = None

    model_config = {"from_attributes": True}
