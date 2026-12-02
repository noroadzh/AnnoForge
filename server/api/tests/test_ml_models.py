from unittest.mock import AsyncMock, MagicMock, patch

import pytest
from httpx import AsyncClient


async def _auth(client: AsyncClient) -> dict[str, str]:
    await client.post(
        "/api/v1/auth/register",
        json={"email": "mlm@example.com", "password": "secret1", "display_name": "M"},
    )
    login = await client.post(
        "/api/v1/auth/login",
        json={"email": "mlm@example.com", "password": "secret1"},
    )
    return {"Authorization": f"Bearer {login.json()['access_token']}"}


@pytest.mark.asyncio
async def test_ml_models_proxy(client: AsyncClient) -> None:
    headers = await _auth(client)
    mock_response = MagicMock()
    mock_response.raise_for_status = MagicMock()
    mock_response.json = MagicMock(
        return_value={
            "models": [
                {"name": "mock-detect", "modalities": ["image"]},
                {"name": "yolo-detect", "modalities": ["image"], "mode": "stub"},
            ]
        }
    )
    mock_client = MagicMock()
    mock_client.__aenter__ = AsyncMock(return_value=mock_client)
    mock_client.__aexit__ = AsyncMock(return_value=None)
    mock_client.get = AsyncMock(return_value=mock_response)

    with patch("app.api.routes.ml_models.httpx.AsyncClient", return_value=mock_client):
        resp = await client.get("/api/v1/ml/models", headers=headers)
    assert resp.status_code == 200
    names = {m["name"] for m in resp.json()["models"]}
    assert "mock-detect" in names
    assert "yolo-detect" in names
    mock_client.get.assert_awaited()


@pytest.mark.asyncio
async def test_ml_models_requires_auth(client: AsyncClient) -> None:
    resp = await client.get("/api/v1/ml/models")
    assert resp.status_code == 401
