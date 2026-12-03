from datetime import datetime
from uuid import uuid4

from sqlalchemy import DateTime, Integer, String, Text, func
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.types import JSON, Uuid

from app.db.base import Base


class SystemLog(Base):
    __tablename__ = "system_logs"

    id: Mapped[Uuid] = mapped_column(Uuid(as_uuid=True), primary_key=True, default=uuid4)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), index=True
    )
    level: Mapped[str] = mapped_column(String(16), nullable=False, index=True)
    logger_name: Mapped[str] = mapped_column(String(128), nullable=False, default="")
    message: Mapped[str] = mapped_column(Text, nullable=False)
    service: Mapped[str] = mapped_column(String(32), nullable=False, default="api")
    request_id: Mapped[str | None] = mapped_column(String(64), nullable=True)
    extra_json: Mapped[dict] = mapped_column(JSON, nullable=False, default=dict)
    # numeric level for filtering (logging levels)
    level_no: Mapped[int] = mapped_column(Integer, nullable=False, default=20)
