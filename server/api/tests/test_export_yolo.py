import pytest
from httpx import AsyncClient


async def _auth(client: AsyncClient, email: str) -> dict[str, str]:
    await client.post(
        "/api/v1/auth/register",
        json={"email": email, "password": "secret1", "display_name": "Y"},
    )
    login = await client.post(
        "/api/v1/auth/login",
        json={"email": email, "password": "secret1"},
    )
    return {"Authorization": f"Bearer {login.json()['access_token']}"}


@pytest.mark.asyncio
async def test_export_yolo_happy_path(client: AsyncClient) -> None:
    headers = await _auth(client, "yolo@example.com")
    project = (
        await client.post("/api/v1/projects", headers=headers, json={"name": "Yolo"})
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

    resp = await client.get(
        f"/api/v1/projects/{project['id']}/export/yolo",
        headers=headers,
    )
    assert resp.status_code == 200
    body = resp.json()
    assert body["format"] == "yolo-darknet-txt"
    assert body["classes"] == ["car"]
    assert len(body["images"]) == 1
    assert body["images"][0]["lines"] == ["0 0.200000 0.200000 0.200000 0.200000"]

    zip_resp = await client.get(
        f"/api/v1/projects/{project['id']}/export/yolo.zip",
        headers=headers,
    )
    assert zip_resp.status_code == 200
    assert zip_resp.headers["content-type"].startswith("application/zip")
    assert zip_resp.content[:2] == b"PK"
