import pytest
from httpx import AsyncClient
from sqlalchemy import select

from app.db.models.audit_event import AuditEvent
from app.db.session import get_session_factory


async def _auth(client: AsyncClient, email: str) -> dict[str, str]:
    await client.post(
        "/api/v1/auth/register",
        json={"email": email, "password": "secret1", "display_name": "D"},
    )
    login = await client.post(
        "/api/v1/auth/login",
        json={"email": email, "password": "secret1"},
    )
    return {"Authorization": f"Bearer {login.json()['access_token']}"}


@pytest.mark.asyncio
async def test_admin_can_hard_delete_project(client: AsyncClient) -> None:
    headers = await _auth(client, "delete-admin@example.com")
    project = (
        await client.post(
            "/api/v1/projects",
            headers=headers,
            json={"name": "ToDelete"},
        )
    ).json()
    project_id = project["id"]
    await client.post(
        f"/api/v1/projects/{project_id}/tasks",
        headers=headers,
        json={"modality": "image", "media_key": "x.jpg", "meta": {"width": 10, "height": 10}},
    )

    deleted = await client.delete(f"/api/v1/projects/{project_id}", headers=headers)
    assert deleted.status_code == 204

    missing = await client.get(f"/api/v1/projects/{project_id}", headers=headers)
    assert missing.status_code == 404

    listed = await client.get("/api/v1/projects", headers=headers)
    assert all(p["id"] != project_id for p in listed.json())

    factory = get_session_factory()
    async with factory() as session:
        rows = (
            await session.execute(
                select(AuditEvent).where(AuditEvent.action == "project.delete")
            )
        ).scalars().all()
    assert any(
        (r.meta_json or {}).get("project_id") == project_id
        or (r.resource_id is not None and str(r.resource_id) == project_id)
        for r in rows
    )
    # FK cleared so project row can go away
    assert all(r.project_id is None or str(r.project_id) != project_id for r in rows)


@pytest.mark.asyncio
async def test_delete_requires_admin(client: AsyncClient) -> None:
    owner = await _auth(client, "delete-owner@example.com")
    project = (
        await client.post("/api/v1/projects", headers=owner, json={"name": "Owned"})
    ).json()
    viewer = await _auth(client, "delete-viewer@example.com")
    await client.post(
        f"/api/v1/projects/{project['id']}/members",
        headers=owner,
        json={"email": "delete-viewer@example.com", "role": "viewer"},
    )
    denied = await client.delete(f"/api/v1/projects/{project['id']}", headers=viewer)
    assert denied.status_code == 403
