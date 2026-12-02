from datetime import datetime
from uuid import uuid4

from sqlalchemy import DateTime, ForeignKey, Integer, String, func
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.types import JSON, Uuid

from app.db.base import Base


class Task(Base):
    __tablename__ = "tasks"

    id: Mapped[Uuid] = mapped_column(Uuid(as_uuid=True), primary_key=True, default=uuid4)
    project_id: Mapped[Uuid] = mapped_column(
        Uuid(as_uuid=True), ForeignKey("projects.id"), nullable=False, index=True
    )
    modality: Mapped[str] = mapped_column(String(32), nullable=False, default="image")
    status: Mapped[str] = mapped_column(String(32), nullable=False, default="ready")
    media_bucket: Mapped[str] = mapped_column(String(128), nullable=False, default="")
    media_key: Mapped[str] = mapped_column(String(512), nullable=False, default="")
    meta_json: Mapped[dict] = mapped_column(JSON, nullable=False, default=dict)
    assignee_id: Mapped[Uuid | None] = mapped_column(Uuid(as_uuid=True), nullable=True)
    locked_by: Mapped[Uuid | None] = mapped_column(Uuid(as_uuid=True), nullable=True)
    locked_until: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    annotation_version: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), onupdate=func.now()
    )

    project: Mapped["Project"] = relationship(back_populates="tasks")  # noqa: F821
    annotations: Mapped[list["Annotation"]] = relationship(  # noqa: F821
        back_populates="task", cascade="all, delete-orphan"
    )
