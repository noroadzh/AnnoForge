from unittest.mock import AsyncMock, patch

import pytest
from httpx import AsyncClient


async def _auth(client: AsyncClient, email: str) -> dict[str, str]:
    await client.post(
        "/api/v1/auth/register",
        json={"email": email, "password": "secret1", "display_name": email},
    )
    login = await client.post(
        "/api/v1/auth/login",
        json={"email": email, "password": "secret1"},
    )
    return {"Authorization": f"Bearer {login.json()['access_token']}"}


@pytest.mark.asyncio
async def test_admin_accept_reject_and_annotator_forbidden(client: AsyncClient) -> None:
    admin = await _auth(client, "review-admin@example.com")
    project = (
        await client.post("/api/v1/projects", headers=admin, json={"name": "Review"})
    ).json()
    task = (
        await client.post(
            f"/api/v1/projects/{project['id']}/tasks",
            headers=admin,
            json={"modality": "image", "media_key": "a.jpg"},
        )
    ).json()

    annotator = await _auth(client, "review-ann@example.com")
    await client.post(
        f"/api/v1/projects/{project['id']}/members",
        headers=admin,
        json={"email": "review-ann@example.com", "role": "annotator"},
    )

    await client.patch(
        f"/api/v1/tasks/{task['id']}",
        headers=annotator,
        json={"status": "submitted"},
    )

    denied = await client.patch(
        f"/api/v1/tasks/{task['id']}",
        headers=annotator,
        json={"status": "accepted"},
    )
    assert denied.status_code == 403

    with patch("app.realtime.bus.emit_project_event", new_callable=AsyncMock) as emit:
        accepted = await client.patch(
            f"/api/v1/tasks/{task['id']}",
            headers=admin,
            json={"status": "accepted"},
        )
    assert accepted.status_code == 200
    assert accepted.json()["status"] == "accepted"
    emit.assert_awaited()
    _pid, payload = emit.await_args.args
    assert payload["type"] == "task.updated"
    assert payload["status"] == "accepted"
    assert payload["task_id"] == task["id"]

    rejected = await client.patch(
        f"/api/v1/tasks/{task['id']}",
        headers=admin,
        json={"status": "rejected"},
    )
    assert rejected.status_code == 200
    assert rejected.json()["status"] == "rejected"
