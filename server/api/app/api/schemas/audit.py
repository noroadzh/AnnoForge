from datetime import datetime
from typing import Any
from uuid import UUID

from pydantic import BaseModel


class AuditEventOut(BaseModel):
    id: UUID
    created_at: datetime
    actor_id: UUID
    actor_email: str | None = None
    project_id: UUID | None
    action: str
    resource_type: str
    resource_id: UUID | None
    meta_json: dict[str, Any]

    model_config = {"from_attributes": True}
