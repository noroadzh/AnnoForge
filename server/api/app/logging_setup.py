"""Install stdout + DB-backed system log handler."""

from __future__ import annotations

import asyncio
import logging
from typing import Any

from app.core.settings import get_settings
from app.services.system_log_service import append_system_log, min_level_no


class DbLogHandler(logging.Handler):
    """Fail-soft handler that schedules async inserts into system_logs."""

    def emit(self, record: logging.LogRecord) -> None:
        settings = get_settings()
        if not settings.system_log_enabled:
            return
        if record.levelno < min_level_no(settings):
            return
        # Avoid recursive logging from our own DB layer noise at DEBUG
        if record.name.startswith("sqlalchemy"):
            return
        try:
            msg = self.format(record)
            extra: dict[str, Any] = {}
            if record.exc_info:
                extra["exc_info"] = self.formatException(record.exc_info)[:4000]
            coro = append_system_log(
                level=record.levelname,
                level_no=record.levelno,
                logger_name=record.name,
                message=msg,
                service="api",
                extra=extra or None,
                settings=settings,
            )
            try:
                loop = asyncio.get_running_loop()
                loop.create_task(coro)
            except RuntimeError:
                asyncio.run(coro)
        except Exception:  # noqa: BLE001 — never break the app for logging
            self.handleError(record)


_installed = False


def install_logging() -> None:
    global _installed
    if _installed:
        return
    settings = get_settings()
    root = logging.getLogger()
    if not root.handlers:
        logging.basicConfig(
            level=logging.INFO,
            format="%(asctime)s %(levelname)s [%(name)s] %(message)s",
        )
    handler = DbLogHandler()
    handler.setLevel(min_level_no(settings))
    handler.setFormatter(logging.Formatter("%(message)s"))
    root.addHandler(handler)
    _installed = True
