from pydantic import BaseModel, ConfigDict

from app.api.schemas.task import TaskOut


class ZipImportOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    created: list[TaskOut]
    skipped: list[str]
