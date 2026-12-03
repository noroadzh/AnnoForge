import os
from pathlib import Path

_DB = Path(__file__).resolve().parent.parent / "data" / "test_annoforge.db"
_DB.parent.mkdir(parents=True, exist_ok=True)
if _DB.exists():
    _DB.unlink()

os.environ["ANNOFORGE_DATABASE_URL"] = f"sqlite+aiosqlite:///{_DB}"
os.environ["ANNOFORGE_JWT_SECRET"] = "test-secret-key-at-least-32-bytes!!"
os.environ["ANNOFORGE_DB_AUTO_CREATE"] = "true"
os.environ["ANNOFORGE_CELERY_EAGER"] = "true"
os.environ["ANNOFORGE_ML_BASE_URL"] = "http://ml.test"

import pytest
from httpx import ASGITransport, AsyncClient

from app.core.settings import get_settings
from app.db.session import init_db, reset_engine
from app.main import create_app


@pytest.fixture
async def client():
    # Pin env to this fixture's DB so unit db_session cannot leak a different URL.
    os.environ["ANNOFORGE_DATABASE_URL"] = f"sqlite+aiosqlite:///{_DB}"
    get_settings.cache_clear()
    reset_engine()
    # Reload celery conf after settings clear
    from workers import celery_app as celery_mod

    celery_mod.celery_app.conf.task_always_eager = True
    celery_mod.celery_app.conf.task_eager_propagates = True

    if _DB.exists():
        _DB.unlink()
    await init_db()
    app = create_app()
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        yield ac
    reset_engine()
    get_settings.cache_clear()
