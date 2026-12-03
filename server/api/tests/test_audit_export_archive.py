from uuid import UUID

import pytest
from httpx import AsyncClient
from sqlalchemy import select

from app.db.models.audit_event import AuditEvent
from app.db.session import get_session_factory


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


async def _actions_for_project(project_id: str) -> list[str]:
    factory = get_session_factory()
    async with factory() as session:
        rows = (
            await session.execute(
                select(AuditEvent).where(AuditEvent.project_id == UUID(project_id))
            )
        ).scalars().all()
        return [r.action for r in rows]


@pytest.mark.asyncio
async def test_export_and_archive_write_audit(client: AsyncClient) -> None:
    headers = await _auth(client, "audit@example.com")
    project = (
        await client.post("/api/v1/projects", headers=headers, json={"name": "Audit"})
    ).json()
    project_id = project["id"]

    json_export = await client.get(
        f"/api/v1/projects/{project_id}/export/annotations",
        headers=headers,
    )
    assert json_export.status_code == 200

    coco_export = await client.get(
        f"/api/v1/projects/{project_id}/export/coco",
        headers=headers,
    )
    assert coco_export.status_code == 200

    archived = await client.patch(
        f"/api/v1/projects/{project_id}",
        headers=headers,
        json={"status": "archived"},
    )
    assert archived.status_code == 200

    actions = await _actions_for_project(project_id)
    assert "export.annotations" in actions
    assert "export.coco" in actions
    assert "project.archive" in actions

    listed = await client.get(
        f"/api/v1/projects/{project_id}/audit-events",
        headers=headers,
    )
    assert listed.status_code == 200
    body = listed.json()
    assert len(body) >= 3
    assert body[0]["created_at"] >= body[-1]["created_at"]
    assert {row["action"] for row in body} >= {
        "export.annotations",
        "export.coco",
        "project.archive",
    }
    assert body[0]["actor_email"] == "audit@example.com"


@pytest.mark.asyncio
async def test_audit_list_forbidden_for_non_admin(client: AsyncClient) -> None:
    admin = await _auth(client, "audit-admin@example.com")
    project = (
        await client.post("/api/v1/projects", headers=admin, json={"name": "A2"})
    ).json()
    other = await _auth(client, "audit-viewer@example.com")
    await client.post(
        f"/api/v1/projects/{project['id']}/members",
        headers=admin,
        json={"email": "audit-viewer@example.com", "role": "viewer"},
    )
    denied = await client.get(
        f"/api/v1/projects/{project['id']}/audit-events",
        headers=other,
    )
    assert denied.status_code == 403


@pytest.mark.asyncio
async def test_member_add_writes_audit(client: AsyncClient) -> None:
    admin = await _auth(client, "member-audit-admin@example.com")
    await _auth(client, "member-audit-user@example.com")
    project = (
        await client.post(
            "/api/v1/projects", headers=admin, json={"name": "Members"}
        )
    ).json()
    added = await client.post(
        f"/api/v1/projects/{project['id']}/members",
        headers=admin,
        json={"email": "member-audit-user@example.com", "role": "annotator"},
    )
    assert added.status_code == 200
    events = await client.get(
        f"/api/v1/projects/{project['id']}/audit-events",
        headers=admin,
    )
    assert events.status_code == 200
    assert any(e["action"] == "member.add" for e in events.json())
