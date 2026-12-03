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
async def test_admin_assigns_and_me_lists(client: AsyncClient) -> None:
    admin = await _auth(client, "assign-admin@example.com")
    annotator = await _auth(client, "assign-ann@example.com")
    project = (
        await client.post("/api/v1/projects", headers=admin, json={"name": "Assign"})
    ).json()
    await client.post(
        f"/api/v1/projects/{project['id']}/members",
        headers=admin,
        json={"email": "assign-ann@example.com", "role": "annotator"},
    )
    task = (
        await client.post(
            f"/api/v1/projects/{project['id']}/tasks",
            headers=admin,
            json={"modality": "image", "media_key": "a.jpg"},
        )
    ).json()
    me = (await client.get("/api/v1/auth/me", headers=annotator)).json()

    assigned = await client.patch(
        f"/api/v1/tasks/{task['id']}",
        headers=admin,
        json={"assignee_id": me["id"]},
    )
    assert assigned.status_code == 200
    assert assigned.json()["assignee_id"] == me["id"]
    assert assigned.json()["assignee_email"] == "assign-ann@example.com"

    filtered = await client.get(
        f"/api/v1/projects/{project['id']}/tasks",
        headers=annotator,
        params={"assignee_id": "me"},
    )
    assert filtered.status_code == 200
    assert len(filtered.json()) == 1
    assert filtered.json()[0]["id"] == task["id"]

    mine = await client.get("/api/v1/me/tasks", headers=annotator)
    assert mine.status_code == 200
    assert any(t["id"] == task["id"] for t in mine.json())

    audit = await client.get(
        f"/api/v1/projects/{project['id']}/audit-events",
        headers=admin,
    )
    assert audit.status_code == 200
    assert any(e["action"] == "task.assign" for e in audit.json())

    accepted = await client.patch(
        f"/api/v1/tasks/{task['id']}",
        headers=admin,
        json={"status": "accepted"},
    )
    assert accepted.status_code == 200
    audit2 = await client.get(
        f"/api/v1/projects/{project['id']}/audit-events",
        headers=admin,
    )
    assert any(e["action"] == "task.status" for e in audit2.json())


@pytest.mark.asyncio
async def test_annotator_cannot_assign(client: AsyncClient) -> None:
    admin = await _auth(client, "forbid-admin@example.com")
    annotator = await _auth(client, "forbid-ann@example.com")
    project = (
        await client.post("/api/v1/projects", headers=admin, json={"name": "Forbid"})
    ).json()
    await client.post(
        f"/api/v1/projects/{project['id']}/members",
        headers=admin,
        json={"email": "forbid-ann@example.com", "role": "annotator"},
    )
    task = (
        await client.post(
            f"/api/v1/projects/{project['id']}/tasks",
            headers=admin,
            json={"modality": "image", "media_key": "b.jpg"},
        )
    ).json()
    me = (await client.get("/api/v1/auth/me", headers=annotator)).json()
    denied = await client.patch(
        f"/api/v1/tasks/{task['id']}",
        headers=annotator,
        json={"assignee_id": me["id"]},
    )
    assert denied.status_code == 403
