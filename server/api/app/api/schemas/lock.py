from datetime import datetime
from uuid import UUID

from pydantic import BaseModel


class TaskLockOut(BaseModel):
    task_id: UUID
    locked_by: UUID | None
    locked_until: datetime | None
    holder_email: str | None = None
    held_by_me: bool = False
