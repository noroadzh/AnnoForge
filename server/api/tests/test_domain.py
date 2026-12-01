import pytest
from httpx import AsyncClient


async def _auth_headers(client: AsyncClient, email: str = "u@example.com") -> dict[str, str]:
    await client.post(
        "/api/v1/auth/register",
        json={"email": email, "password": "secret1", "display_name": "U"},
    )
    login = await client.post(
        "/api/v1/auth/login",
        json={"email": email, "password": "secret1"},
    )
    token = login.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}


@pytest.mark.asyncio
async def test_project_task_annotation_flow(client: AsyncClient) -> None:
    headers = await _auth_headers(client)

    denied = await client.post(
        "/api/v1/projects",
        json={"name": "P1"},
    )
    assert denied.status_code == 401

    created = await client.post(
        "/api/v1/projects",
        headers=headers,
        json={"name": "Demo", "description": "d"},
    )
    assert created.status_code == 200
    project_id = created.json()["id"]

    listed = await client.get("/api/v1/projects", headers=headers)
    assert listed.status_code == 200
    assert any(p["id"] == project_id for p in listed.json())

    detail = await client.get(f"/api/v1/projects/{project_id}", headers=headers)
    assert detail.status_code == 200
    assert detail.json()["name"] == "Demo"

    other = await _auth_headers(client, email="other@example.com")
    forbidden = await client.get(f"/api/v1/projects/{project_id}", headers=other)
    assert forbidden.status_code == 403

    task = await client.post(
        f"/api/v1/projects/{project_id}/tasks",
        headers=headers,
        json={"modality": "image", "media_key": "demo/1.jpg"},
    )
    assert task.status_code == 200
    task_id = task.json()["id"]
    assert task.json()["annotation_version"] == 0

    tasks = await client.get(f"/api/v1/projects/{project_id}/tasks", headers=headers)
    assert len(tasks.json()) == 1

    empty = await client.get(f"/api/v1/tasks/{task_id}/annotations", headers=headers)
    assert empty.status_code == 200
    assert empty.json()["version"] == 0
    assert empty.json()["items"] == []

    saved = await client.put(
        f"/api/v1/tasks/{task_id}/annotations",
        headers=headers,
        json={
            "version": 0,
            "items": [
                {
                    "ann_type": "bbox",
                    "label_id": "car",
                    "payload": {"x": 1, "y": 2, "w": 3, "h": 4},
                    "status": "draft",
                }
            ],
        },
    )
    assert saved.status_code == 200
    assert saved.json()["version"] == 1
    assert saved.json()["items"][0]["ann_type"] == "bbox"

    conflict = await client.put(
        f"/api/v1/tasks/{task_id}/annotations",
        headers=headers,
        json={"version": 0, "items": []},
    )
    assert conflict.status_code == 409

    ok2 = await client.put(
        f"/api/v1/tasks/{task_id}/annotations",
        headers=headers,
        json={"version": 1, "items": []},
    )
    assert ok2.status_code == 200
    assert ok2.json()["version"] == 2


@pytest.mark.asyncio
async def test_health_still_ok(client: AsyncClient) -> None:
    resp = await client.get("/health")
    assert resp.status_code == 200
    assert resp.json() == {"status": "ok"}
