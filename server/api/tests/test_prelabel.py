import base64
from pathlib import Path
from unittest.mock import AsyncMock, MagicMock, patch

import pytest
from httpx import AsyncClient

from app.core.settings import get_settings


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


def _write_local_media(key: str, data: bytes) -> None:
    root = Path(get_settings().media_local_root)
    path = root / key
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)


@pytest.mark.asyncio
async def test_prelabel_job_writes_candidates(client: AsyncClient) -> None:
    headers = await _auth_headers(client)
    project = (
        await client.post("/api/v1/projects", headers=headers, json={"name": "PL"})
    ).json()
    media_key = f"{project['id']}/a.jpg"
    _write_local_media(media_key, b"fake-image-bytes")
    task = (
        await client.post(
            f"/api/v1/projects/{project['id']}/tasks",
            headers=headers,
            json={"modality": "image", "media_key": media_key},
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

    post_json = mock_client.post.await_args.kwargs["json"]
    extra = post_json["inputs"][0]["extra"]
    assert extra["image_b64"] == base64.b64encode(b"fake-image-bytes").decode("ascii")

    anns = await client.get(f"/api/v1/tasks/{task['id']}/annotations", headers=headers)
    assert anns.status_code == 200
    items = anns.json()["items"]
    assert len(items) == 1
    assert items[0]["source"] == "model"
    assert items[0]["status"] == "candidate"
    assert items[0]["ann_type"] == "bbox"

    refreshed = await client.get(f"/api/v1/tasks/{task['id']}", headers=headers)
    assert refreshed.status_code == 200
    assert refreshed.json()["status"] == "prelabeled"

    filtered = await client.get(
        f"/api/v1/projects/{project['id']}/tasks",
        headers=headers,
        params={"status": "prelabeled"},
    )
    assert filtered.status_code == 200
    assert len(filtered.json()) == 1
    assert filtered.json()[0]["id"] == task["id"]


@pytest.mark.asyncio
async def test_prelabel_text_task_with_llm_preference(client: AsyncClient) -> None:
    headers = await _auth_headers(client)
    # unique email already used in other tests — register distinct
    await client.post(
        "/api/v1/auth/register",
        json={"email": "pl-text@example.com", "password": "secret1", "display_name": "PLT"},
    )
    login = await client.post(
        "/api/v1/auth/login",
        json={"email": "pl-text@example.com", "password": "secret1"},
    )
    headers = {"Authorization": f"Bearer {login.json()['access_token']}"}
    project = (
        await client.post("/api/v1/projects", headers=headers, json={"name": "PL-Text"})
    ).json()
    task = (
        await client.post(
            f"/api/v1/projects/{project['id']}/tasks",
            headers=headers,
            json={"modality": "text", "media_key": "", "meta": {"text": "hello world"}},
        )
    ).json()

    fake_json = {
        "annotations": [
            {
                "label_id": "llm",
                "ann_type": "preference_pair",
                "payload": {
                    "a_ref": "response_a",
                    "b_ref": "response_b",
                    "chosen": "a",
                },
                "source": "model",
                "model_name": "llm-preference",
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
            json={"model": "llm-preference", "task_ids": [task["id"]]},
        )
    assert created.status_code == 200
    job_id = created.json()["id"]
    job = await client.get(f"/api/v1/prelabel-jobs/{job_id}", headers=headers)
    assert job.json()["status"] == "succeeded"
    post_json = mock_client.post.await_args.kwargs["json"]
    assert post_json["inputs"][0]["modality"] == "text"
    assert post_json["inputs"][0]["extra"].get("text") == "hello world"
    assert "image_b64" not in post_json["inputs"][0]["extra"]

    anns = await client.get(f"/api/v1/tasks/{task['id']}/annotations", headers=headers)
    assert anns.json()["items"][0]["ann_type"] == "preference_pair"


@pytest.mark.asyncio
async def test_prelabel_fails_when_media_missing(client: AsyncClient) -> None:
    from uuid import UUID

    from workers.tasks_prelabel import _run_job

    await client.post(
        "/api/v1/auth/register",
        json={"email": "pl2@example.com", "password": "secret1", "display_name": "PL2"},
    )
    login = await client.post(
        "/api/v1/auth/login",
        json={"email": "pl2@example.com", "password": "secret1"},
    )
    headers = {"Authorization": f"Bearer {login.json()['access_token']}"}

    project = (
        await client.post("/api/v1/projects", headers=headers, json={"name": "PL2"})
    ).json()
    task = (
        await client.post(
            f"/api/v1/projects/{project['id']}/tasks",
            headers=headers,
            json={"modality": "image", "media_key": "missing/nope.jpg"},
        )
    ).json()

    with patch("app.services.prelabel_service.run_prelabel_job.delay"):
        created = await client.post(
            f"/api/v1/projects/{project['id']}/prelabel-jobs",
            headers=headers,
            json={"model": "mock-detect", "task_ids": [task["id"]]},
        )
    assert created.status_code == 200
    job_id = created.json()["id"]

    with patch("app.realtime.bus.emit_project_event", new_callable=AsyncMock) as broadcast:
        with pytest.raises(RuntimeError, match="media not found"):
            await _run_job(UUID(job_id))

    job = await client.get(f"/api/v1/prelabel-jobs/{job_id}", headers=headers)
    assert job.json()["status"] == "failed"
    assert "media" in (job.json()["error"] or "").lower()
    broadcast.assert_awaited()
    _project_id, payload = broadcast.await_args.args
    assert payload["type"] == "prelabel.done"
    assert payload["status"] == "failed"
    assert payload["job_id"] == job_id


@pytest.mark.asyncio
async def test_prelabel_retry_after_failure(client: AsyncClient) -> None:
    await client.post(
        "/api/v1/auth/register",
        json={"email": "pl-retry@example.com", "password": "secret1", "display_name": "PLR"},
    )
    login = await client.post(
        "/api/v1/auth/login",
        json={"email": "pl-retry@example.com", "password": "secret1"},
    )
    headers = {"Authorization": f"Bearer {login.json()['access_token']}"}

    project = (
        await client.post("/api/v1/projects", headers=headers, json={"name": "PL-Retry"})
    ).json()
    media_key = f"{project['id']}/retry.jpg"
    task = (
        await client.post(
            f"/api/v1/projects/{project['id']}/tasks",
            headers=headers,
            json={"modality": "image", "media_key": media_key},
        )
    ).json()

    with patch("app.services.prelabel_service.run_prelabel_job.delay"):
        created = await client.post(
            f"/api/v1/projects/{project['id']}/prelabel-jobs",
            headers=headers,
            json={"model": "mock-detect", "task_ids": [task["id"]]},
        )
    assert created.status_code == 200
    job_id = created.json()["id"]

    # Force failed state without running worker
    from uuid import UUID

    from app.db.session import get_session_factory
    from app.repositories.prelabel_repo import PreLabelRepository

    factory = get_session_factory()
    async with factory() as db:
        job_row = await PreLabelRepository(db).get(UUID(job_id))
        assert job_row is not None
        job_row.status = "failed"
        job_row.error = "media not found"
        job_row.progress = 0
        await db.commit()

    with patch("app.services.prelabel_service.run_prelabel_job.delay") as delay:
        retried = await client.post(
            f"/api/v1/prelabel-jobs/{job_id}/retry",
            headers=headers,
        )
    assert retried.status_code == 200
    body = retried.json()
    assert body["status"] == "queued"
    assert body["error"] is None
    assert body["progress"] == 0
    delay.assert_called_once_with(job_id)

    # Non-retryable while queued
    with patch("app.services.prelabel_service.run_prelabel_job.delay"):
        bad = await client.post(
            f"/api/v1/prelabel-jobs/{job_id}/retry",
            headers=headers,
        )
    assert bad.status_code == 409
    assert bad.json()["code"] == "JOB_FAILED"
