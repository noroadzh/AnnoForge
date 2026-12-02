import io
import zipfile

import pytest
from httpx import AsyncClient


async def _auth(client: AsyncClient, email: str) -> dict[str, str]:
    await client.post(
        "/api/v1/auth/register",
        json={"email": email, "password": "secret1", "display_name": "Z"},
    )
    login = await client.post(
        "/api/v1/auth/login",
        json={"email": email, "password": "secret1"},
    )
    return {"Authorization": f"Bearer {login.json()['access_token']}"}


def _zip_bytes(members: dict[str, bytes]) -> bytes:
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w") as zf:
        for name, data in members.items():
            zf.writestr(name, data)
    return buf.getvalue()


@pytest.mark.asyncio
async def test_import_zip_creates_image_tasks(client: AsyncClient) -> None:
    headers = await _auth(client, "zip-ok@example.com")
    project = (
        await client.post("/api/v1/projects", headers=headers, json={"name": "Zip"})
    ).json()
    payload = _zip_bytes(
        {
            "a.jpg": b"jpeg-bytes",
            "notes.txt": b"skip-me",
            "folder/b.png": b"\x89PNG",
            "__MACOSX/._a.jpg": b"junk",
        }
    )
    resp = await client.post(
        f"/api/v1/projects/{project['id']}/media/import-zip",
        headers=headers,
        files={"file": ("batch.zip", io.BytesIO(payload), "application/zip")},
    )
    assert resp.status_code == 200
    body = resp.json()
    assert len(body["created"]) == 2
    assert {t["modality"] for t in body["created"]} == {"image"}
    assert all(t["media_key"] for t in body["created"])
    skipped = body["skipped"]
    assert any("notes.txt" in s for s in skipped)
