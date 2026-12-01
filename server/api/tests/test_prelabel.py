from unittest.mock import AsyncMock, MagicMock, patch

import httpx
import pytest
from httpx import AsyncClient


async def _auth_headers(client: AsyncClient) -> dict[str, str]:
    await client.post(
        "/api/v1/auth/register",
        json={"email": "pl@example.com", "password": "secret1", "display_name": "PL"},
    )
    login = await client.post(
        "/api/v1/auth/login",
        json={"email": "pl@example.com", "password": "secret1"},
    )
    return {"Authorization": f"Bearer {login.json()['access_token']}"}


@pytest.mark.asyncio
async def test_prelabel_job_writes_candidates(client: AsyncClient) -> None:
    headers = await _auth_headers(client)
    project = (
        await client.post("/api/v1/projects", headers=headers, json={"name": "PL"})
    ).json()
    task = (
        await client.post(
            f"/api/v1/projects/{project['id']}/tasks",
            headers=headers,
            json={"modality": "image", "media_key": "a.jpg"},
        )
    ).json()

    fake_json = {
        "annotations": [
            {
                "label_id": "mock",
                "ann_type": "bbox",
                "payload": {"x": 10, "y": 10, "w": 100, "h": 80},
                "source": "model",
                "model_name": "mock-detect",
                "status": "candidate",
            }
        ]
    }

    mock_response = MagicMock()
    mock_response.raise_for_status = MagicMock()
    mock_response.json = MagicMock(return_value=fake_json)

    mock_client = MagicMock()
    mock_client.__aenter__ = AsyncMock(return_value=mock_client)
    mock_client.__aexit__ = AsyncMock(return_value=None)
    mock_client.post = AsyncMock(return_value=mock_response)

    with patch("workers.tasks_prelabel.httpx.AsyncClient", return_value=mock_client):
        created = await client.post(
            f"/api/v1/projects/{project['id']}/prelabel-jobs",
            headers=headers,
            json={"model": "mock-detect", "task_ids": [task["id"]]},
        )
    assert created.status_code == 200
    job_id = created.json()["id"]

    job = await client.get(f"/api/v1/prelabel-jobs/{job_id}", headers=headers)
    assert job.status_code == 200
    assert job.json()["status"] == "succeeded"
    assert job.json()["progress"] == 100

    anns = await client.get(f"/api/v1/tasks/{task['id']}/annotations", headers=headers)
    assert anns.status_code == 200
    items = anns.json()["items"]
    assert len(items) == 1
    assert items[0]["source"] == "model"
    assert items[0]["status"] == "candidate"
    assert items[0]["ann_type"] == "bbox"
