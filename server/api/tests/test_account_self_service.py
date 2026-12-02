import pytest
from httpx import AsyncClient


async def _auth(client: AsyncClient, email: str, password: str = "secret1") -> dict[str, str]:
    await client.post(
        "/api/v1/auth/register",
        json={"email": email, "password": password, "display_name": "Old"},
    )
    login = await client.post(
        "/api/v1/auth/login",
        json={"email": email, "password": password},
    )
    return {"Authorization": f"Bearer {login.json()['access_token']}"}


@pytest.mark.asyncio
async def test_update_display_name(client: AsyncClient) -> None:
    headers = await _auth(client, "acct@example.com")
    patched = await client.patch(
        "/api/v1/auth/me",
        headers=headers,
        json={"display_name": "New Name"},
    )
    assert patched.status_code == 200
    assert patched.json()["display_name"] == "New Name"
    me = await client.get("/api/v1/auth/me", headers=headers)
    assert me.json()["display_name"] == "New Name"


@pytest.mark.asyncio
async def test_change_password(client: AsyncClient) -> None:
    headers = await _auth(client, "pw@example.com", password="secret1")
    bad = await client.post(
        "/api/v1/auth/me/password",
        headers=headers,
        json={"current_password": "wrong", "new_password": "secret2"},
    )
    assert bad.status_code == 401

    ok = await client.post(
        "/api/v1/auth/me/password",
        headers=headers,
        json={"current_password": "secret1", "new_password": "secret2"},
    )
    assert ok.status_code == 204

    denied = await client.post(
        "/api/v1/auth/login",
        json={"email": "pw@example.com", "password": "secret1"},
    )
    assert denied.status_code == 401

    login = await client.post(
        "/api/v1/auth/login",
        json={"email": "pw@example.com", "password": "secret2"},
    )
    assert login.status_code == 200
