import pytest
from httpx import AsyncClient


@pytest.mark.asyncio
async def test_register_login_me(client: AsyncClient) -> None:
    reg = await client.post(
        "/api/v1/auth/register",
        json={"email": "a@example.com", "password": "secret1", "display_name": "A"},
    )
    assert reg.status_code == 200
    body = reg.json()
    assert body["email"] == "a@example.com"
    assert "password" not in body
    assert "password_hash" not in body

    dup = await client.post(
        "/api/v1/auth/register",
        json={"email": "a@example.com", "password": "secret1"},
    )
    assert dup.status_code == 409

    bad = await client.post(
        "/api/v1/auth/login",
        json={"email": "a@example.com", "password": "wrong"},
    )
    assert bad.status_code == 401

    login = await client.post(
        "/api/v1/auth/login",
        json={"email": "a@example.com", "password": "secret1"},
    )
    assert login.status_code == 200
    token = login.json()["access_token"]

    me = await client.get("/api/v1/auth/me", headers={"Authorization": f"Bearer {token}"})
    assert me.status_code == 200
    assert me.json()["email"] == "a@example.com"

    unauth = await client.get("/api/v1/auth/me")
    assert unauth.status_code == 401

    logged_out = await client.post(
        "/api/v1/auth/logout",
        headers={"Authorization": f"Bearer {token}"},
    )
    assert logged_out.status_code == 204

    no_token = await client.post("/api/v1/auth/logout")
    assert no_token.status_code == 401
