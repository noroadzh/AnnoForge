"""Persist and query application system logs."""

from __future__ import annotations

import logging
from datetime import datetime, timedelta, timezone
from typing import Any
from uuid import UUID

from sqlalchemy import delete, func, or_, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.settings import Settings, get_settings
from app.db.models.system_log import SystemLog

_LEVEL_MAP = {
    "DEBUG": logging.DEBUG,
    "INFO": logging.INFO,
    "WARNING": logging.WARNING,
    "ERROR": logging.ERROR,
    "CRITICAL": logging.CRITICAL,
}


def min_level_no(settings: Settings | None = None) -> int:
    s = settings or get_settings()
    return _LEVEL_MAP.get(s.system_log_min_level.upper(), logging.INFO)


async def append_system_log(
    *,
    level: str,
    level_no: int,
    logger_name: str,
    message: str,
    service: str = "api",
    request_id: str | None = None,
    extra: dict[str, Any] | None = None,
    settings: Settings | None = None,
) -> SystemLog | None:
    s = settings or get_settings()
    if not s.system_log_enabled:
        return None
    if level_no < min_level_no(s):
        return None
    from app.db.session import get_session_factory

    factory = get_session_factory()
    async with factory() as session:
        row = SystemLog(
            level=level.upper(),
            level_no=level_no,
            logger_name=(logger_name or "")[:128],
            message=message[:8000],
            service=service,
            request_id=request_id,
            extra_json=extra or {},
        )
        session.add(row)
        await session.commit()
        await session.refresh(row)
        return row


async def prune_system_logs(settings: Settings | None = None) -> int:
    s = settings or get_settings()
    days = max(1, int(s.system_log_retention_days))
    cutoff = datetime.now(timezone.utc) - timedelta(days=days)
    from app.db.session import get_session_factory

    factory = get_session_factory()
    async with factory() as session:
        result = await session.execute(delete(SystemLog).where(SystemLog.created_at < cutoff))
        await session.commit()
        return int(result.rowcount or 0)


class SystemLogService:
    def __init__(self, db: AsyncSession) -> None:
        self.db = db

    async def list_logs(
        self,
        *,
        level: str | None = None,
        q: str | None = None,
        limit: int = 100,
    ) -> list[SystemLog]:
        capped = max(1, min(limit, 500))
        stmt = select(SystemLog).order_by(SystemLog.created_at.desc()).limit(capped)
        if level:
            stmt = stmt.where(SystemLog.level == level.upper())
        if q:
            like = f"%{q.lower()}%"
            stmt = stmt.where(
                or_(
                    func.lower(SystemLog.message).like(like),
                    func.lower(SystemLog.logger_name).like(like),
                )
            )
        return list((await self.db.execute(stmt)).scalars().all())
