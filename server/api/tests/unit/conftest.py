"""Unit-test fixtures: isolated settings/DB, no HTTP client."""

import os
from pathlib import Path

_DB = Path(__file__).resolve().parents[2] / "data" / "unit_test.db"
_DB.parent.mkdir(parents=True, exist_ok=True)

os.environ.setdefault("ANNOFORGE_DATABASE_URL", f"sqlite+aiosqlite:///{_DB}")
os.environ.setdefault("ANNOFORGE_JWT_SECRET", "unit-test-secret-key-32bytes-min!")
os.environ.setdefault("ANNOFORGE_DB_AUTO_CREATE", "true")
os.environ.setdefault("ANNOFORGE_CELERY_EAGER", "true")

import pytest

from app.core.settings import Settings, get_settings
from app.db.session import init_db, reset_engine


@pytest.fixture
def settings() -> Settings:
    get_settings.cache_clear()
    return Settings(
        jwt_secret="unit-test-secret-key-32bytes-min!",
        jwt_expire_minutes=60,
        database_url=f"sqlite+aiosqlite:///{_DB}",
    )


@pytest.fixture
async def db_session():
    # Force dedicated DB so parent integration conftest env does not leak in.
    os.environ["ANNOFORGE_DATABASE_URL"] = f"sqlite+aiosqlite:///{_DB}"
    get_settings.cache_clear()
    reset_engine()
    if _DB.exists():
        _DB.unlink()
    await init_db()
    from app.db.session import get_session_factory

    factory = get_session_factory()
    async with factory() as session:
        yield session
    reset_engine()
    get_settings.cache_clear()
