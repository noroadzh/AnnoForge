import pytest
from httpx import AsyncClient


async def _auth(client: AsyncClient, email: str) -> dict[str, str]:
    await client.post(
        "/api/v1/auth/register",
        json={"email": email, "password": "secret1", "display_name": "E"},
    )
    login = await client.post(
        "/api/v1/auth/login",
        json={"email": email, "password": "secret1"},
    )
    return {"Authorization": f"Bearer {login.json()['access_token']}"}


@pytest.mark.asyncio
async def test_export_coco_happy_path(client: AsyncClient) -> None:
    headers = await _auth(client, "coco@example.com")
    project = (
        await client.post("/api/v1/projects", headers=headers, json={"name": "Coco"})
    ).json()
    await client.put(
        f"/api/v1/projects/{project['id']}/label-schema",
        headers=headers,
        json={"definition": {"labels": [{"id": "car", "name": "Car"}]}},
    )
    task = (
        await client.post(
            f"/api/v1/projects/{project['id']}/tasks",
            headers=headers,
            json={"modality": "image", "media_key": "demo/1.jpg"},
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
                    "payload": {"x": 1, "y": 2, "w": 3, "h": 4},
                    "status": "draft",
                },
                {
                    "ann_type": "polygon",
                    "label_id": "car",
                    "payload": {"points": [[0, 0], [10, 0], [10, 5]]},
                    "status": "draft",
                },
            ],
        },
    )

    resp = await client.get(
        f"/api/v1/projects/{project['id']}/export/coco",
        headers=headers,
    )
    assert resp.status_code == 200
    body = resp.json()
    assert len(body["images"]) == 1
    assert body["images"][0]["file_name"] == "demo/1.jpg"
    assert body["categories"][0]["name"] == "Car"
    assert len(body["annotations"]) == 2
    assert body["annotations"][0]["bbox"] == [1, 2, 3, 4]
    assert body["annotations"][1]["segmentation"] == [[0, 0, 10, 0, 10, 5]]


@pytest.mark.asyncio
async def test_export_coco_empty_project(client: AsyncClient) -> None:
    headers = await _auth(client, "coco-empty@example.com")
    project = (
        await client.post("/api/v1/projects", headers=headers, json={"name": "Empty"})
    ).json()
    resp = await client.get(
        f"/api/v1/projects/{project['id']}/export/coco",
        headers=headers,
    )
    assert resp.status_code == 200
    body = resp.json()
    assert body["images"] == []
    assert body["annotations"] == []
    assert "info" in body


@pytest.mark.asyncio
async def test_export_coco_forbidden_for_non_member(client: AsyncClient) -> None:
    owner = await _auth(client, "coco-owner@example.com")
    project = (
        await client.post("/api/v1/projects", headers=owner, json={"name": "Private"})
    ).json()
    other = await _auth(client, "coco-other@example.com")
    resp = await client.get(
        f"/api/v1/projects/{project['id']}/export/coco",
        headers=other,
    )
    assert resp.status_code == 403
