"""Unit-test fixtures: isolated settings/DB, no HTTP client."""

import os
from pathlib import Path

_DB = Path(__file__).resolve().parents[2] / "data" / "unit_test.db"
_DB.parent.mkdir(parents=True, exist_ok=True)

# Do not override a DATABASE_URL already set by parent integration conftest.
_PARENT_DATABASE_URL = os.environ.get("ANNOFORGE_DATABASE_URL")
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
    prev_url = os.environ.get("ANNOFORGE_DATABASE_URL")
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
    # Restore parent URL so integration `client` fixture keeps its own DB file.
    if prev_url is not None:
        os.environ["ANNOFORGE_DATABASE_URL"] = prev_url
    elif _PARENT_DATABASE_URL is not None:
        os.environ["ANNOFORGE_DATABASE_URL"] = _PARENT_DATABASE_URL
    else:
        os.environ.pop("ANNOFORGE_DATABASE_URL", None)
    get_settings.cache_clear()
