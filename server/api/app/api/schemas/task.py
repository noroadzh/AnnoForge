from datetime import datetime
from typing import Any
from uuid import UUID

from pydantic import BaseModel, Field


class TaskCreate(BaseModel):
    modality: str = Field(default="image", max_length=32)
    media_key: str = Field(default="", max_length=512)
    media_bucket: str = Field(default="", max_length=128)
    meta: dict[str, Any] = Field(default_factory=dict)


class TaskOut(BaseModel):
    id: UUID
    project_id: UUID
    modality: str
    status: str
    media_key: str
    media_bucket: str
    meta_json: dict[str, Any]
    annotation_version: int
    assignee_id: UUID | None = None
    assignee_email: str | None = None

    model_config = {"from_attributes": True}


class AnnotationItem(BaseModel):
    id: UUID | None = None
    label_id: str = ""
    ann_type: str
    payload: dict[str, Any] = Field(default_factory=dict)
    source: str = "human"
    model_name: str | None = None
    status: str = "draft"


class AnnotationPutRequest(BaseModel):
    version: int
    items: list[AnnotationItem]


class AnnotationOut(BaseModel):
    id: UUID
    label_id: str
    ann_type: str
    payload_json: dict[str, Any]
    source: str
    model_name: str | None
    status: str

    model_config = {"from_attributes": True}


class AnnotationListOut(BaseModel):
    version: int
    items: list[AnnotationOut]


class AnnotationRevisionOut(BaseModel):
    id: UUID
    task_id: UUID
    version: int
    actor_id: UUID
    items_json: list[dict[str, Any]]
    created_at: datetime

    model_config = {"from_attributes": True}


class AnnotationRevisionRestoreRequest(BaseModel):
    version: int


class TaskStatusUpdate(BaseModel):
    """Backward-compatible alias; prefer TaskUpdate. """

    status: str = Field(min_length=1, max_length=32)


class TaskUpdate(BaseModel):
    status: str | None = Field(default=None, min_length=1, max_length=32)
    assignee_id: UUID | None = None


class AcceptPrelabelRequest(BaseModel):
    annotation_ids: list[UUID] | None = None


class DiscardPrelabelRequest(BaseModel):
    annotation_ids: list[UUID] | None = None
