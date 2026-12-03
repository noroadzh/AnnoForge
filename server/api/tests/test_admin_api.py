import os

import pytest


async def _register_login(client, email: str, password: str = "password123") -> str:
    await client.post(
        "/api/v1/auth/register",
        json={"email": email, "password": password, "display_name": "T"},
    )
    r = await client.post("/api/v1/auth/login", json={"email": email, "password": password})
    assert r.status_code == 200
    return r.json()["access_token"]


@pytest.mark.asyncio
async def test_admin_me_and_gate(client, monkeypatch):
    admin_email = "admin@example.com"
    other_email = "user@example.com"
    monkeypatch.setenv("ANNOFORGE_PLATFORM_ADMIN_EMAILS", admin_email)
    from app.core.settings import get_settings

    get_settings.cache_clear()

    admin_tok = await _register_login(client, admin_email)
    user_tok = await _register_login(client, other_email)

    me_admin = await client.get(
        "/api/v1/admin/me", headers={"Authorization": f"Bearer {admin_tok}"}
    )
    assert me_admin.status_code == 200
    assert me_admin.json()["is_platform_admin"] is True

    me_user = await client.get(
        "/api/v1/admin/me", headers={"Authorization": f"Bearer {user_tok}"}
    )
    assert me_user.status_code == 200
    assert me_user.json()["is_platform_admin"] is False

    denied = await client.get(
        "/api/v1/admin/users", headers={"Authorization": f"Bearer {user_tok}"}
    )
    assert denied.status_code == 403

    users = await client.get(
        "/api/v1/admin/users", headers={"Authorization": f"Bearer {admin_tok}"}
    )
    assert users.status_code == 200
    target = next(u for u in users.json() if u["email"] == other_email)

    patched = await client.patch(
        f"/api/v1/admin/users/{target['id']}",
        headers={"Authorization": f"Bearer {admin_tok}"},
        json={"is_active": False},
    )
    assert patched.status_code == 200
    assert patched.json()["is_active"] is False

    login = await client.post(
        "/api/v1/auth/login", json={"email": other_email, "password": "password123"}
    )
    assert login.status_code == 401

    get_settings.cache_clear()
    os.environ.pop("ANNOFORGE_PLATFORM_ADMIN_EMAILS", None)


@pytest.mark.asyncio
async def test_oidc_login_unconfigured_501(client):
    r = await client.get("/api/v1/auth/oidc/login", follow_redirects=False)
    assert r.status_code == 501


@pytest.mark.asyncio
async def test_system_logs_and_login_audit(client, monkeypatch):
    admin_email = "log-admin@example.com"
    monkeypatch.setenv("ANNOFORGE_PLATFORM_ADMIN_EMAILS", admin_email)
    from app.core.settings import get_settings
    from app.services.system_log_service import append_system_log
    import logging

    get_settings.cache_clear()
    admin_tok = await _register_login(client, admin_email)

    bad = await client.post(
        "/api/v1/auth/login",
        json={"email": "nobody@example.com", "password": "wrong"},
    )
    assert bad.status_code == 401

    await append_system_log(
        level="ERROR",
        level_no=logging.ERROR,
        logger_name="test.admin",
        message="synthetic error for admin list",
    )

    denied = await client.get("/api/v1/admin/system-logs")
    assert denied.status_code == 401

    user_tok = await _register_login(client, "log-user@example.com")
    forbidden = await client.get(
        "/api/v1/admin/system-logs",
        headers={"Authorization": f"Bearer {user_tok}"},
    )
    assert forbidden.status_code == 403

    logs = await client.get(
        "/api/v1/admin/system-logs",
        headers={"Authorization": f"Bearer {admin_tok}"},
        params={"level": "ERROR"},
    )
    assert logs.status_code == 200
    assert any("synthetic error" in row["message"] for row in logs.json())

    audits = await client.get(
        "/api/v1/admin/audit-events",
        headers={"Authorization": f"Bearer {admin_tok}"},
    )
    assert audits.status_code == 200
    actions = {e["action"] for e in audits.json()}
    assert "auth.login_fail" in actions
    assert "auth.login_ok" in actions

    get_settings.cache_clear()
    os.environ.pop("ANNOFORGE_PLATFORM_ADMIN_EMAILS", None)
