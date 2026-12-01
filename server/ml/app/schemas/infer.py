from typing import Any

from pydantic import BaseModel, Field


class InferInput(BaseModel):
    media_uri: str = ""
    modality: str = "image"
    extra: dict[str, Any] = Field(default_factory=dict)


class InferRequest(BaseModel):
    model: str
    inputs: list[InferInput]
    params: dict[str, Any] = Field(default_factory=dict)


class AnnotationDTO(BaseModel):
    label_id: str = ""
    ann_type: str
    payload: dict[str, Any] = Field(default_factory=dict)
    source: str = "model"
    model_name: str | None = None
    status: str = "candidate"


class InferResponse(BaseModel):
    annotations: list[AnnotationDTO]
