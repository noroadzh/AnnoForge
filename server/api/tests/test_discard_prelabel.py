import pytest
from httpx import AsyncClient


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
async def test_discard_prelabel_removes_candidates(client: AsyncClient) -> None:
    headers = await _auth(client, "discard@example.com")
    project = (await client.post("/api/v1/projects", headers=headers, json={"name": "D"})).json()
    task = (
        await client.post(
            f"/api/v1/projects/{project['id']}/tasks",
            headers=headers,
            json={"modality": "image"},
        )
    ).json()
    saved = await client.put(
        f"/api/v1/tasks/{task['id']}/annotations",
        headers=headers,
        json={
            "version": 0,
            "items": [
                {
                    "ann_type": "bbox",
                    "label_id": "car",
                    "payload": {"x": 1, "y": 2, "w": 3, "h": 4},
                    "source": "model",
                    "status": "candidate",
                },
                {
                    "ann_type": "bbox",
                    "label_id": "car",
                    "payload": {"x": 5, "y": 6, "w": 7, "h": 8},
                    "source": "human",
                    "status": "draft",
                },
            ],
        },
    )
    assert saved.status_code == 200
    assert saved.json()["version"] == 1

    discarded = await client.post(
        f"/api/v1/tasks/{task['id']}/annotations/discard-prelabel",
        headers=headers,
        json={},
    )
    assert discarded.status_code == 200
    body = discarded.json()
    assert body["version"] == 2
    assert len(body["items"]) == 1
    assert body["items"][0]["source"] == "human"
    assert body["items"][0]["status"] == "draft"


@pytest.mark.asyncio
async def test_discard_prelabel_empty_422(client: AsyncClient) -> None:
    headers = await _auth(client, "discard-empty@example.com")
    project = (await client.post("/api/v1/projects", headers=headers, json={"name": "E"})).json()
    task = (
        await client.post(
            f"/api/v1/projects/{project['id']}/tasks",
            headers=headers,
            json={"modality": "image"},
        )
    ).json()
    resp = await client.post(
        f"/api/v1/tasks/{task['id']}/annotations/discard-prelabel",
        headers=headers,
        json={},
    )
    assert resp.status_code == 422
