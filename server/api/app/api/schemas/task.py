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


class TaskStatusUpdate(BaseModel):
    status: str = Field(min_length=1, max_length=32)


class AcceptPrelabelRequest(BaseModel):
    annotation_ids: list[UUID] | None = None


class DiscardPrelabelRequest(BaseModel):
    annotation_ids: list[UUID] | None = None
