import os

# Must set before app imports settings/engine
os.environ["ANNOFORGE_DATABASE_URL"] = "sqlite+aiosqlite:///:memory:"
os.environ["ANNOFORGE_JWT_SECRET"] = "test-secret-key-at-least-32-bytes!!"
os.environ["ANNOFORGE_DB_AUTO_CREATE"] = "true"

import pytest
from httpx import ASGITransport, AsyncClient

from app.core.settings import get_settings
from app.db.session import init_db, reset_engine
from app.main import create_app


@pytest.fixture
async def client():
    get_settings.cache_clear()
    reset_engine()
    await init_db()
    app = create_app()
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        yield ac
    reset_engine()
    get_settings.cache_clear()
