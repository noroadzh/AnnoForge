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
