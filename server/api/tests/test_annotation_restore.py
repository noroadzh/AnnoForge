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
async def test_restore_prior_revision(client: AsyncClient) -> None:
    headers = await _auth(client, "restore@example.com")
    project = (
        await client.post("/api/v1/projects", headers=headers, json={"name": "Restore"})
    ).json()
    task = (
        await client.post(
            f"/api/v1/projects/{project['id']}/tasks",
            headers=headers,
            json={"modality": "image", "media_key": "a.jpg", "meta": {}},
        )
    ).json()

    v1 = await client.put(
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
    assert v1.status_code == 200

    revisions = (
        await client.get(
            f"/api/v1/tasks/{task['id']}/annotation-revisions",
            headers=headers,
        )
    ).json()
    first_id = revisions[0]["id"]

    v2 = await client.put(
        f"/api/v1/tasks/{task['id']}/annotations",
        headers=headers,
        json={
            "version": 1,
            "items": [
                {
                    "ann_type": "bbox",
                    "label_id": "truck",
                    "payload": {"x": 9, "y": 9, "w": 1, "h": 1},
                    "status": "draft",
                }
            ],
        },
    )
    assert v2.status_code == 200
    assert v2.json()["items"][0]["label_id"] == "truck"

    restored = await client.post(
        f"/api/v1/tasks/{task['id']}/annotation-revisions/{first_id}/restore",
        headers=headers,
        json={"version": 2},
    )
    assert restored.status_code == 200
    body = restored.json()
    assert body["version"] == 3
    assert body["items"][0]["label_id"] == "car"
    assert body["items"][0]["payload_json"]["x"] == 1
