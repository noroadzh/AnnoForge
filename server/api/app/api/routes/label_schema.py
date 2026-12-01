from uuid import UUID

from fastapi import APIRouter

from app.api.schemas.label_schema import LabelSchemaOut, LabelSchemaPut
from app.core.deps import CurrentUser, DbSession
from app.services.label_schema_service import LabelSchemaService

router = APIRouter(tags=["label-schema"])


@router.get("/projects/{project_id}/label-schema", response_model=LabelSchemaOut)
async def get_label_schema(project_id: UUID, db: DbSession, user: CurrentUser) -> LabelSchemaOut:
    row = await LabelSchemaService(db).get(user, project_id)
    return LabelSchemaOut.model_validate(row)


@router.put("/projects/{project_id}/label-schema", response_model=LabelSchemaOut)
async def put_label_schema(
    project_id: UUID,
    body: LabelSchemaPut,
    db: DbSession,
    user: CurrentUser,
) -> LabelSchemaOut:
    row = await LabelSchemaService(db).put(user, project_id, body.definition)
    return LabelSchemaOut.model_validate(row)
