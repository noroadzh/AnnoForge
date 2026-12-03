import pytest

from app.core.errors import AppError
from app.core.settings import Settings
from app.core.security import hash_password
from app.db.models import User
from app.services.auth_service import AuthService


@pytest.mark.asyncio
async def test_login_rejects_inactive_user(db_session) -> None:
    settings = Settings(jwt_secret="unit-test-secret-key-32bytes-min!")
    user = User(
        email="disabled@example.com",
        password_hash=hash_password("password123"),
        display_name="Disabled",
        is_active=False,
    )
    db_session.add(user)
    await db_session.commit()

    svc = AuthService(db_session, settings)
    with pytest.raises(AppError) as ei:
        await svc.login(email="disabled@example.com", password="password123")
    assert ei.value.status_code == 401
