from fastapi import APIRouter, HTTPException

from app.adapters.registry import get_adapter
from app.schemas.infer import AnnotationDTO, InferRequest, InferResponse

router = APIRouter(prefix="/v1", tags=["infer"])


@router.post("/infer", response_model=InferResponse)
def infer(body: InferRequest) -> InferResponse:
    adapter = get_adapter(body.model)
    if adapter is None:
        raise HTTPException(status_code=404, detail={"code": "MODEL_NOT_FOUND", "message": body.model})
    try:
        raw = adapter.predict(
            [i.model_dump() for i in body.inputs],
            body.params,
        )
    except ValueError as exc:
        raise HTTPException(
            status_code=400,
            detail={"code": "INVALID_INPUT", "message": str(exc)},
        ) from exc
    return InferResponse(annotations=[AnnotationDTO.model_validate(x) for x in raw])
