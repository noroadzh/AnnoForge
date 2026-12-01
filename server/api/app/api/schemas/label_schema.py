from typing import Any
from uuid import UUID

from pydantic import BaseModel, Field


class LabelSchemaPut(BaseModel):
    definition: dict[str, Any] = Field(default_factory=dict)


class LabelSchemaOut(BaseModel):
    project_id: UUID
    version: int
    definition_json: dict[str, Any]

    model_config = {"from_attributes": True}
