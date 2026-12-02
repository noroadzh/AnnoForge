import pytest
from httpx import AsyncClient


async def _auth(client: AsyncClient, email: str) -> dict[str, str]:
    await client.post(
        "/api/v1/auth/register",
        json={"email": email, "password": "secret1", "display_name": "S"},
    )
    login = await client.post(
        "/api/v1/auth/login",
        json={"email": email, "password": "secret1"},
    )
    return {"Authorization": f"Bearer {login.json()['access_token']}"}


@pytest.mark.asyncio
async def test_project_stats_by_status(client: AsyncClient) -> None:
    headers = await _auth(client, "stats@example.com")
    project = (
        await client.post("/api/v1/projects", headers=headers, json={"name": "Stats"})
    ).json()
    t1 = (
        await client.post(
            f"/api/v1/projects/{project['id']}/tasks",
            headers=headers,
            json={"modality": "image", "media_key": "a.jpg"},
        )
    ).json()
    await client.post(
        f"/api/v1/projects/{project['id']}/tasks",
        headers=headers,
        json={"modality": "image", "media_key": "b.jpg"},
    )
    await client.patch(
        f"/api/v1/tasks/{t1['id']}",
        headers=headers,
        json={"status": "submitted"},
    )

    resp = await client.get(
        f"/api/v1/projects/{project['id']}/stats",
        headers=headers,
    )
    assert resp.status_code == 200
    body = resp.json()
    assert body["total"] == 2
    assert body["by_status"]["submitted"] == 1
    assert body["by_status"]["ready"] == 1
    assert any(row["assignee_id"] is None for row in body["by_assignee"])
