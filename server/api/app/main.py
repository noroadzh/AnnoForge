import asyncio
from contextlib import asynccontextmanager
from collections.abc import AsyncIterator
from pathlib import Path

from fastapi import FastAPI

from app.api.router import api_router
from app.api.routes import health, metrics, ready
from app.core.errors import AppError, app_error_handler
from app.core.settings import get_settings


@asynccontextmanager
async def lifespan(_app: FastAPI) -> AsyncIterator[None]:
    settings = get_settings()
    if settings.database_url.startswith("sqlite"):
        # Ensure parent dir exists for file-based SQLite
        raw = settings.database_url.split("///")[-1]
        if raw and raw != ":memory:" and not raw.startswith("file:"):
            Path(raw).parent.mkdir(parents=True, exist_ok=True)
    if settings.db_auto_create:
        from app.db.session import init_db

        await init_db()

    from app.logging_setup import install_logging
    from app.services.system_log_service import prune_system_logs

    install_logging()
    try:
        await prune_system_logs(settings)
    except Exception:  # noqa: BLE001 — pruning must not block startup
        pass

    from app.realtime.bus import subscribe_realtime

    stop = asyncio.Event()
    subscriber = asyncio.create_task(subscribe_realtime(stop), name="realtime-subscriber")
    try:
        yield
    finally:
        stop.set()
        subscriber.cancel()
        try:
            await subscriber
        except asyncio.CancelledError:
            pass


def create_app() -> FastAPI:
    settings = get_settings()
    app = FastAPI(title=settings.app_name, lifespan=lifespan)
    app.add_exception_handler(AppError, app_error_handler)
    app.include_router(health.router)
    app.include_router(ready.router)
    app.include_router(metrics.router)
    app.include_router(api_router)
    return app


app = create_app()
