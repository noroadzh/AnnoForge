import logging

import pytest

from app.core.settings import Settings
from app.services.system_log_service import append_system_log, prune_system_logs


@pytest.mark.asyncio
async def test_append_and_respects_min_level(db_session) -> None:
    settings = Settings(
        jwt_secret="unit-test-secret-key-32bytes-min!",
        system_log_enabled=True,
        system_log_min_level="INFO",
        system_log_retention_days=14,
    )
    # Force settings used by append via explicit arg
    row = await append_system_log(
        level="INFO",
        level_no=logging.INFO,
        logger_name="test.logger",
        message="hello system log",
        settings=settings,
    )
    assert row is not None
    assert row.message == "hello system log"

    skipped = await append_system_log(
        level="DEBUG",
        level_no=logging.DEBUG,
        logger_name="test.logger",
        message="debug skip",
        settings=settings,
    )
    assert skipped is None


@pytest.mark.asyncio
async def test_prune_runs(db_session) -> None:
    settings = Settings(
        jwt_secret="unit-test-secret-key-32bytes-min!",
        system_log_retention_days=14,
    )
    deleted = await prune_system_logs(settings)
    assert deleted >= 0
