import httpx
from fastapi import APIRouter

from app.core.deps import AppSettings, CurrentUser
from app.core.errors import AppError

router = APIRouter(tags=["ml"])


@router.get("/ml/models")
async def list_ml_models(_user: CurrentUser, settings: AppSettings) -> dict:
    try:
        async with httpx.AsyncClient(base_url=settings.ml_base_url, timeout=10.0) as client:
            resp = await client.get("/v1/models")
            resp.raise_for_status()
            return resp.json()
    except httpx.HTTPError as exc:
        raise AppError(
            "ML_UNAVAILABLE",
            f"ML models unavailable: {exc}",
            status_code=502,
        ) from exc
