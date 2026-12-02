import pytest
from httpx import AsyncClient
from starlette.testclient import TestClient

from app.main import create_app


async def _auth_headers(client: AsyncClient, email: str, name: str = "U") -> dict[str, str]:
    await client.post(
        "/api/v1/auth/register",
        json={"email": email, "password": "secret1", "display_name": name},
    )
    login = await client.post(
        "/api/v1/auth/login",
        json={"email": email, "password": "secret1"},
    )
    return {"Authorization": f"Bearer {login.json()['access_token']}"}


async def _token(client: AsyncClient, email: str) -> str:
    await client.post(
        "/api/v1/auth/register",
        json={"email": email, "password": "secret1", "display_name": "U"},
    )
    login = await client.post(
        "/api/v1/auth/login",
        json={"email": email, "password": "secret1"},
    )
    return login.json()["access_token"]


@pytest.mark.asyncio
async def test_ready(client: AsyncClient) -> None:
    resp = await client.get("/ready")
    assert resp.status_code == 200
    body = resp.json()
    assert body["status"] in {"ready", "degraded"}
    assert body["checks"]["database"] is True
    assert "redis" in body["checks"]


@pytest.mark.asyncio
async def test_members_roles_and_export(client: AsyncClient) -> None:
    admin_h = await _auth_headers(client, "admin@example.com", "Admin")
    viewer_h = await _auth_headers(client, "viewer@example.com", "Viewer")
    outsider_h = await _auth_headers(client, "out@example.com", "Out")

    project = await client.post(
        "/api/v1/projects",
        headers=admin_h,
        json={"name": "Handoff", "description": ""},
    )
    assert project.status_code == 200
    project_id = project.json()["id"]

    added = await client.post(
        f"/api/v1/projects/{project_id}/members",
        headers=admin_h,
        json={"email": "viewer@example.com", "role": "viewer"},
    )
    assert added.status_code == 200
    assert added.json()["role"] == "viewer"

    members = await client.get(f"/api/v1/projects/{project_id}/members", headers=admin_h)
    assert members.status_code == 200
    assert len(members.json()) == 2

    # viewer cannot create tasks
    denied = await client.post(
        f"/api/v1/projects/{project_id}/tasks",
        headers=viewer_h,
        json={"modality": "image", "media_key": "a.jpg"},
    )
    assert denied.status_code == 403

    # admin can
    task = await client.post(
        f"/api/v1/projects/{project_id}/tasks",
        headers=admin_h,
        json={"modality": "image", "media_key": "a.jpg"},
    )
    assert task.status_code == 200
    task_id = task.json()["id"]

    saved = await client.put(
        f"/api/v1/tasks/{task_id}/annotations",
        headers=admin_h,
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

    # viewer can export / read
    exported = await client.get(
        f"/api/v1/projects/{project_id}/export/annotations",
        headers=viewer_h,
    )
    assert exported.status_code == 200
    body = exported.json()
    assert body["project_id"] == project_id
    assert len(body["tasks"]) == 1
    assert len(body["tasks"][0]["annotations"]) == 1

    # outsider cannot
    forbidden = await client.get(
        f"/api/v1/projects/{project_id}/export/annotations",
        headers=outsider_h,
    )
    assert forbidden.status_code == 403

    # promote viewer → annotator then write works
    patched = await client.patch(
        f"/api/v1/projects/{project_id}/members/{added.json()['user_id']}",
        headers=admin_h,
        json={"role": "annotator"},
    )
    assert patched.status_code == 200
    ok_write = await client.put(
        f"/api/v1/tasks/{task_id}/annotations",
        headers=viewer_h,
        json={"version": 1, "items": []},
    )
    assert ok_write.status_code == 200


@pytest.mark.asyncio
async def test_websocket_subscribe(client: AsyncClient) -> None:
    token = await _token(client, "ws@example.com")
    headers = {"Authorization": f"Bearer {token}"}
    project = await client.post(
        "/api/v1/projects",
        headers=headers,
        json={"name": "WS", "description": ""},
    )
    project_id = project.json()["id"]

    # Use sync TestClient for WebSocket (same app + DB settings already initialized)
    with TestClient(create_app()) as tc:
        with tc.websocket_connect(f"/api/v1/ws?token={token}") as ws:
            ws.send_json({"action": "subscribe", "project_id": project_id})
            msg = ws.receive_json()
            assert msg["ok"] is True
            assert msg["subscribed"] == project_id
