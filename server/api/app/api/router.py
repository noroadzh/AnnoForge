from fastapi import APIRouter

from app.api.routes import (
    admin,
    audit,
    auth,
    export,
    label_schema,
    media,
    members,
    ml_models,
    oidc,
    prelabel,
    projects,
    tasks,
    ws,
)

api_router = APIRouter(prefix="/api/v1")
api_router.include_router(auth.router)
api_router.include_router(oidc.router)
api_router.include_router(admin.router)
api_router.include_router(projects.router)
api_router.include_router(members.router)
api_router.include_router(label_schema.router)
api_router.include_router(media.router)
api_router.include_router(tasks.router)
api_router.include_router(prelabel.router)
api_router.include_router(ml_models.router)
api_router.include_router(export.router)
api_router.include_router(audit.router)
api_router.include_router(ws.router)
