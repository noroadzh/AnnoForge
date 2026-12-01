from fastapi import APIRouter

from app.adapters.registry import list_models

router = APIRouter(prefix="/v1", tags=["models"])


@router.get("/models")
def models() -> dict:
    return {"models": list_models()}
