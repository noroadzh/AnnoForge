import pytest
from httpx import AsyncClient


async def _auth(client: AsyncClient, email: str) -> dict[str, str]:
    await client.post(
        "/api/v1/auth/register",
        json={"email": email, "password": "secret1", "display_name": "P"},
    )
    login = await client.post(
        "/api/v1/auth/login",
        json={"email": email, "password": "secret1"},
    )
    return {"Authorization": f"Bearer {login.json()['access_token']}"}


@pytest.mark.asyncio
async def test_export_preferences_includes_pair(client: AsyncClient) -> None:
    headers = await _auth(client, "pref-export@example.com")
    project = (
        await client.post("/api/v1/projects", headers=headers, json={"name": "Pref"})
    ).json()
    task = (
        await client.post(
            f"/api/v1/projects/{project['id']}/tasks",
            headers=headers,
            json={
                "modality": "llm_preference",
                "media_key": "",
                "meta": {
                    "prompt": "Q?",
                    "response_a": "A",
                    "response_b": "B",
                },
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
                    "ann_type": "preference_pair",
                    "label_id": "preference",
                    "payload": {
                        "a_ref": "response_a",
                        "b_ref": "response_b",
                        "chosen": "b",
                    },
                    "status": "draft",
                }
            ],
        },
    )

    resp = await client.get(
        f"/api/v1/projects/{project['id']}/export/preferences",
        headers=headers,
    )
    assert resp.status_code == 200
    body = resp.json()
    assert body["format"] == "annoforge-preference-v1"
    assert len(body["items"]) == 1
    assert body["items"][0]["pairs"][0]["payload"]["chosen"] == "b"
