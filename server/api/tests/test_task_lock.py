from unittest.mock import AsyncMock, patch

from httpx import AsyncClient


async def _auth_headers(client: AsyncClient, email: str = "lock@example.com") -> dict[str, str]:
    await client.post(
        "/api/v1/auth/register",
        json={"email": email, "password": "password123", "display_name": email},
    )
    login = await client.post(
        "/api/v1/auth/login",
        json={"email": email, "password": "password123"},
    )
    token = login.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}


async def _project_and_task(client: AsyncClient, headers: dict[str, str]) -> tuple[str, str]:
    project = (
        await client.post("/api/v1/projects", headers=headers, json={"name": "LockProj"})
    ).json()
    task = (
        await client.post(
            f"/api/v1/projects/{project['id']}/tasks",
            headers=headers,
            json={"modality": "image", "media_key": "a.jpg"},
        )
    ).json()
    return project["id"], task["id"]


async def test_acquire_heartbeat_release(client: AsyncClient) -> None:
    headers = await _auth_headers(client)
    _, task_id = await _project_and_task(client, headers)

    free = await client.get(f"/api/v1/tasks/{task_id}/lock", headers=headers)
    assert free.status_code == 200
    assert free.json()["locked_by"] is None
    assert free.json()["held_by_me"] is False

    acquired = await client.post(f"/api/v1/tasks/{task_id}/lock", headers=headers)
    assert acquired.status_code == 200
    body = acquired.json()
    assert body["held_by_me"] is True
    assert body["locked_by"] is not None
    assert body["locked_until"] is not None

    hb = await client.post(f"/api/v1/tasks/{task_id}/lock/heartbeat", headers=headers)
    assert hb.status_code == 200
    assert hb.json()["held_by_me"] is True

    released = await client.delete(f"/api/v1/tasks/{task_id}/lock", headers=headers)
    assert released.status_code == 200
    assert released.json()["locked_by"] is None
    assert released.json()["held_by_me"] is False


async def test_lock_conflict_with_another_user(client: AsyncClient) -> None:
    owner = await _auth_headers(client, email="owner-lock@example.com")
    project_id, task_id = await _project_and_task(client, owner)

    other = await _auth_headers(client, email="other-lock@example.com")
    await client.post(
        f"/api/v1/projects/{project_id}/members",
        headers=owner,
        json={"email": "other-lock@example.com", "role": "annotator"},
    )

    first = await client.post(f"/api/v1/tasks/{task_id}/lock", headers=owner)
    assert first.status_code == 200

    conflict = await client.post(f"/api/v1/tasks/{task_id}/lock", headers=other)
    assert conflict.status_code == 409
    assert conflict.json()["code"] == "LOCK_HELD"
    assert "owner-lock@example.com" in conflict.json()["message"]

    # Owner can re-acquire (extend) their own lock
    again = await client.post(f"/api/v1/tasks/{task_id}/lock", headers=owner)
    assert again.status_code == 200
    assert again.json()["held_by_me"] is True


async def test_acquire_and_release_emit_task_lock(client: AsyncClient) -> None:
    headers = await _auth_headers(client, email="lock-ws@example.com")
    _, task_id = await _project_and_task(client, headers)

    with patch("app.realtime.bus.emit_project_event", new_callable=AsyncMock) as emit:
        acquired = await client.post(f"/api/v1/tasks/{task_id}/lock", headers=headers)
        assert acquired.status_code == 200
        emit.assert_awaited()
        _pid, payload = emit.await_args.args
        assert payload["type"] == "task.lock"
        assert payload["task_id"] == task_id
        assert payload["held"] is True
        assert payload["holder_email"] == "lock-ws@example.com"

        emit.reset_mock()
        released = await client.delete(f"/api/v1/tasks/{task_id}/lock", headers=headers)
        assert released.status_code == 200
        emit.assert_awaited()
        _pid2, payload2 = emit.await_args.args
        assert payload2["type"] == "task.lock"
        assert payload2["held"] is False
        assert payload2["locked_by"] is None


async def test_admin_force_release_other_users_lock(client: AsyncClient) -> None:
    owner = await _auth_headers(client, email="force-owner@example.com")
    project_id, task_id = await _project_and_task(client, owner)

    other = await _auth_headers(client, email="force-other@example.com")
    await client.post(
        f"/api/v1/projects/{project_id}/members",
        headers=owner,
        json={"email": "force-other@example.com", "role": "annotator"},
    )

    held = await client.post(f"/api/v1/tasks/{task_id}/lock", headers=other)
    assert held.status_code == 200

    denied = await client.delete(
        f"/api/v1/tasks/{task_id}/lock?force=true", headers=other
    )
    assert denied.status_code in (403, 409)
    still = await client.get(f"/api/v1/tasks/{task_id}/lock", headers=owner)
    assert still.json()["locked_by"] is not None

    with patch("app.realtime.bus.emit_project_event", new_callable=AsyncMock) as emit:
        forced = await client.delete(
            f"/api/v1/tasks/{task_id}/lock?force=true", headers=owner
        )
        assert forced.status_code == 200
        assert forced.json()["locked_by"] is None
        emit.assert_awaited()
        _pid, payload = emit.await_args.args
        assert payload["type"] == "task.lock"
        assert payload["held"] is False
