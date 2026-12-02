import io

import pytest
from httpx import AsyncClient


async def _auth(client: AsyncClient, email: str) -> dict[str, str]:
    await client.post(
        "/api/v1/auth/register",
        json={"email": email, "password": "secret1", "display_name": "M"},
    )
    login = await client.post(
        "/api/v1/auth/login",
        json={"email": email, "password": "secret1"},
    )
    return {"Authorization": f"Bearer {login.json()['access_token']}"}


@pytest.mark.asyncio
async def test_upload_and_get_media(client: AsyncClient) -> None:
    headers = await _auth(client, "media-ok@example.com")
    project = (
        await client.post("/api/v1/projects", headers=headers, json={"name": "Media"})
    ).json()
    upload = await client.post(
        f"/api/v1/projects/{project['id']}/media/upload",
        headers=headers,
        files={"file": ("shot.png", io.BytesIO(b"\x89PNG\r\n"), "image/png")},
        data={"modality": "image"},
    )
    assert upload.status_code == 200
    task_id = upload.json()["id"]
    assert upload.json()["media_key"]

    got = await client.get(f"/api/v1/tasks/{task_id}/media", headers=headers)
    assert got.status_code == 200
    assert got.content.startswith(b"\x89PNG")
    assert "image" in (got.headers.get("content-type") or "")


@pytest.mark.asyncio
async def test_media_forbidden_for_outsider(client: AsyncClient) -> None:
    owner = await _auth(client, "media-owner@example.com")
    outsider = await _auth(client, "media-out@example.com")
    project = (
        await client.post("/api/v1/projects", headers=owner, json={"name": "Private"})
    ).json()
    upload = await client.post(
        f"/api/v1/projects/{project['id']}/media/upload",
        headers=owner,
        files={"file": ("a.png", io.BytesIO(b"abc"), "image/png")},
    )
    task_id = upload.json()["id"]

    denied = await client.get(f"/api/v1/tasks/{task_id}/media", headers=outsider)
    assert denied.status_code == 403


@pytest.mark.asyncio
async def test_media_not_found_missing_file(client: AsyncClient) -> None:
    headers = await _auth(client, "media-404@example.com")
    project = (
        await client.post("/api/v1/projects", headers=headers, json={"name": "Ghost"})
    ).json()
    task = (
        await client.post(
            f"/api/v1/projects/{project['id']}/tasks",
            headers=headers,
            json={"modality": "image", "media_key": "does/not/exist.png"},
        )
    ).json()
    missing = await client.get(f"/api/v1/tasks/{task['id']}/media", headers=headers)
    assert missing.status_code == 404
