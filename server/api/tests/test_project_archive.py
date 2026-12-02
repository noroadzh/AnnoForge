import pytest
from httpx import AsyncClient


async def _auth(client: AsyncClient, email: str) -> dict[str, str]:
    await client.post(
        "/api/v1/auth/register",
        json={"email": email, "password": "secret1", "display_name": "A"},
    )
    login = await client.post(
        "/api/v1/auth/login",
        json={"email": email, "password": "secret1"},
    )
    return {"Authorization": f"Bearer {login.json()['access_token']}"}


@pytest.mark.asyncio
async def test_archive_hides_from_default_list(client: AsyncClient) -> None:
    headers = await _auth(client, "archive@example.com")
    created = await client.post(
        "/api/v1/projects",
        headers=headers,
        json={"name": "ToArchive"},
    )
    assert created.status_code == 200
    project_id = created.json()["id"]

    patched = await client.patch(
        f"/api/v1/projects/{project_id}",
        headers=headers,
        json={"status": "archived"},
    )
    assert patched.status_code == 200
    assert patched.json()["status"] == "archived"

    listed = await client.get("/api/v1/projects", headers=headers)
    assert listed.status_code == 200
    assert all(p["id"] != project_id for p in listed.json())

    archived_only = await client.get(
        "/api/v1/projects",
        headers=headers,
        params={"status": "archived"},
    )
    assert archived_only.status_code == 200
    assert any(p["id"] == project_id for p in archived_only.json())

    detail = await client.get(f"/api/v1/projects/{project_id}", headers=headers)
    assert detail.status_code == 200
    assert detail.json()["status"] == "archived"


@pytest.mark.asyncio
async def test_archive_requires_admin(client: AsyncClient) -> None:
    owner = await _auth(client, "archive-owner@example.com")
    project = (
        await client.post("/api/v1/projects", headers=owner, json={"name": "Owned"})
    ).json()
    viewer = await _auth(client, "archive-viewer@example.com")
    await client.post(
        f"/api/v1/projects/{project['id']}/members",
        headers=owner,
        json={"email": "archive-viewer@example.com", "role": "viewer"},
    )
    denied = await client.patch(
        f"/api/v1/projects/{project['id']}",
        headers=viewer,
        json={"status": "archived"},
    )
    assert denied.status_code == 403
