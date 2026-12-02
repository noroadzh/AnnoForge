import pytest
from httpx import AsyncClient


async def _auth(client: AsyncClient, email: str) -> dict[str, str]:
    await client.post(
        "/api/v1/auth/register",
        json={"email": email, "password": "secret1", "display_name": "R"},
    )
    login = await client.post(
        "/api/v1/auth/login",
        json={"email": email, "password": "secret1"},
    )
    return {"Authorization": f"Bearer {login.json()['access_token']}"}


@pytest.mark.asyncio
async def test_put_creates_revision_listable(client: AsyncClient) -> None:
    headers = await _auth(client, "rev@example.com")
    project = (
        await client.post("/api/v1/projects", headers=headers, json={"name": "Rev"})
    ).json()
    task = (
        await client.post(
            f"/api/v1/projects/{project['id']}/tasks",
            headers=headers,
            json={"modality": "image", "media_key": "a.jpg", "meta": {}},
        )
    ).json()

    put = await client.put(
        f"/api/v1/tasks/{task['id']}/annotations",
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
    assert put.status_code == 200
    assert put.json()["version"] == 1

    listed = await client.get(
        f"/api/v1/tasks/{task['id']}/annotation-revisions",
        headers=headers,
    )
    assert listed.status_code == 200
    body = listed.json()
    assert len(body) >= 1
    assert body[0]["version"] == 1
    assert body[0]["items_json"][0]["ann_type"] == "bbox"
