from fastapi import APIRouter
from fastapi.responses import JSONResponse
from sqlalchemy import text

from app.core.settings import get_settings
from app.db.session import get_engine

router = APIRouter(tags=["ready"])


async def _redis_ok() -> bool:
    try:
        import redis.asyncio as redis

        client = redis.from_url(
            get_settings().redis_url,
            decode_responses=True,
            socket_connect_timeout=0.5,
            socket_timeout=0.5,
        )
        try:
            return bool(await client.ping())
        finally:
            await client.aclose()
    except Exception:  # noqa: BLE001
        return False


@router.get("/ready")
async def ready() -> JSONResponse:
    try:
        engine = get_engine()
        async with engine.connect() as conn:
            await conn.execute(text("SELECT 1"))
        db_ok = True
    except Exception as exc:  # noqa: BLE001
        return JSONResponse(
            {
                "status": "not_ready",
                "error": str(exc),
                "checks": {"database": False, "redis": False},
            },
            status_code=503,
        )

    redis_ok = await _redis_ok()
    status = "ready" if redis_ok else "degraded"
    return JSONResponse(
        {"status": status, "checks": {"database": db_ok, "redis": redis_ok}},
        status_code=200,
    )
