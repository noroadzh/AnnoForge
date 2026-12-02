from uuid import UUID

import pytest
from httpx import AsyncClient
from sqlalchemy import select

from app.db.models.audit_event import AuditEvent
from app.db.session import get_session_factory


async def _auth(client: AsyncClient, email: str) -> dict[str, str]:
    await client.post(
        "/api/v1/auth/register",
        json={"email": email, "password": "secret1", "display_name": "V"},
    )
    login = await client.post(
        "/api/v1/auth/login",
        json={"email": email, "password": "secret1"},
    )
    return {"Authorization": f"Bearer {login.json()['access_token']}"}


@pytest.mark.asyncio
async def test_export_voc_zip_happy_path(client: AsyncClient) -> None:
    headers = await _auth(client, "voc@example.com")
    project = (
        await client.post("/api/v1/projects", headers=headers, json={"name": "Voc"})
    ).json()
    project_id = project["id"]
    task = (
        await client.post(
            f"/api/v1/projects/{project_id}/tasks",
            headers=headers,
            json={
                "modality": "image",
                "media_key": "demo/1.jpg",
                "meta": {"width": 100, "height": 50},
            },
        )
    ).json()
    await client.put(
        f"/api/v1/tasks/{task['id']}/annotations",
        headers=headers,
        json={
            "version": 0,
            "items": [
                {
                    "ann_type": "bbox",
                    "label_id": "car",
                    "payload": {"x": 10, "y": 5, "w": 20, "h": 10},
                    "status": "draft",
                }
            ],
        },
    )

    zip_resp = await client.get(
        f"/api/v1/projects/{project_id}/export/voc.zip",
        headers=headers,
    )
    assert zip_resp.status_code == 200
    assert zip_resp.headers["content-type"].startswith("application/zip")
    assert zip_resp.content[:2] == b"PK"

    factory = get_session_factory()
    async with factory() as session:
        rows = (
            await session.execute(
                select(AuditEvent).where(
                    AuditEvent.project_id == UUID(project_id),
                    AuditEvent.action == "export.voc_zip",
                )
            )
        ).scalars().all()
    assert len(rows) >= 1
