from fastapi import FastAPI

from app.api.routes import health, infer, models


def create_app() -> FastAPI:
    app = FastAPI(title="AnnoForge ML")
    app.include_router(health.router)
    app.include_router(models.router)
    app.include_router(infer.router)
    return app


app = create_app()
