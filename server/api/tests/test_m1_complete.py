import pytest
from httpx import AsyncClient


async def _auth(client: AsyncClient, email: str = "m1@example.com") -> dict[str, str]:
    await client.post(
        "/api/v1/auth/register",
        json={"email": email, "password": "secret1", "display_name": "M1"},
    )
    login = await client.post(
        "/api/v1/auth/login",
        json={"email": email, "password": "secret1"},
    )
    return {"Authorization": f"Bearer {login.json()['access_token']}"}


@pytest.mark.asyncio
async def test_label_schema_put_get(client: AsyncClient) -> None:
    headers = await _auth(client)
    project = (await client.post("/api/v1/projects", headers=headers, json={"name": "L"})).json()
    put = await client.put(
        f"/api/v1/projects/{project['id']}/label-schema",
        headers=headers,
        json={"definition": {"labels": [{"id": "car", "name": "Car"}]}},
    )
    assert put.status_code == 200
    assert put.json()["version"] == 1
    assert put.json()["definition_json"]["labels"][0]["id"] == "car"

    got = await client.get(f"/api/v1/projects/{project['id']}/label-schema", headers=headers)
    assert got.status_code == 200
    assert got.json()["version"] == 1


@pytest.mark.asyncio
async def test_task_status_and_filter(client: AsyncClient) -> None:
    headers = await _auth(client, email="st@example.com")
    project = (await client.post("/api/v1/projects", headers=headers, json={"name": "S"})).json()
    task = (
        await client.post(
            f"/api/v1/projects/{project['id']}/tasks",
            headers=headers,
            json={"modality": "image", "media_key": "x.jpg"},
        )
    ).json()

    patched = await client.patch(
        f"/api/v1/tasks/{task['id']}",
        headers=headers,
        json={"status": "submitted"},
    )
    assert patched.status_code == 200
    assert patched.json()["status"] == "submitted"

    ready = await client.get(
        f"/api/v1/projects/{project['id']}/tasks",
        headers=headers,
        params={"status": "ready"},
    )
    assert ready.status_code == 200
    assert ready.json() == []

    submitted = await client.get(
        f"/api/v1/projects/{project['id']}/tasks",
        headers=headers,
        params={"status": "submitted"},
    )
    assert len(submitted.json()) == 1


@pytest.mark.asyncio
async def test_accept_prelabel(client: AsyncClient) -> None:
    headers = await _auth(client, email="ap@example.com")
    project = (await client.post("/api/v1/projects", headers=headers, json={"name": "A"})).json()
    task = (
        await client.post(
            f"/api/v1/projects/{project['id']}/tasks",
            headers=headers,
            json={"modality": "image"},
        )
    ).json()
    # Seed a candidate via PUT (simulating model output stored as candidate)
    saved = await client.put(
        f"/api/v1/tasks/{task['id']}/annotations",
        headers=headers,
        json={
            "version": 0,
            "items": [
                {
                    "ann_type": "bbox",
                    "label_id": "car",
                    "payload": {"x": 1, "y": 2, "w": 3, "h": 4},
                    "source": "model",
                    "status": "candidate",
                }
            ],
        },
    )
    assert saved.status_code == 200
    assert saved.json()["version"] == 1

    accepted = await client.post(
        f"/api/v1/tasks/{task['id']}/annotations/accept-prelabel",
        headers=headers,
        json={},
    )
    assert accepted.status_code == 200
    assert accepted.json()["version"] == 2
    item = accepted.json()["items"][0]
    assert item["status"] == "draft"
    assert item["source"] == "human"


@pytest.mark.asyncio
async def test_media_upload_creates_task(client: AsyncClient, tmp_path, monkeypatch) -> None:
    monkeypatch.setenv("ANNOFORGE_MEDIA_BACKEND", "local")
    monkeypatch.setenv("ANNOFORGE_MEDIA_LOCAL_ROOT", str(tmp_path / "media"))
    from app.core.settings import get_settings

    get_settings.cache_clear()

    headers = await _auth(client, email="up@example.com")
    project = (await client.post("/api/v1/projects", headers=headers, json={"name": "U"})).json()

    files = {"file": ("demo.jpg", b"\xff\xd8\xfffakejpeg", "image/jpeg")}
    data = {"modality": "image"}
    resp = await client.post(
        f"/api/v1/projects/{project['id']}/media/upload",
        headers=headers,
        files=files,
        data=data,
    )
    assert resp.status_code == 200
    body = resp.json()
    assert body["media_key"]
    assert body["media_bucket"] == "local"
    assert body["modality"] == "image"
