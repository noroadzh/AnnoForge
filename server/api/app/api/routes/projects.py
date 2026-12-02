from uuid import UUID

from fastapi import APIRouter, Query

from app.api.schemas.project import ProjectCreate, ProjectOut, ProjectUpdate
from app.core.deps import CurrentUser, DbSession
from app.services.project_service import ProjectService

router = APIRouter(prefix="/projects", tags=["projects"])


@router.post("", response_model=ProjectOut)
async def create_project(body: ProjectCreate, db: DbSession, user: CurrentUser) -> ProjectOut:
    project = await ProjectService(db).create(user, name=body.name, description=body.description)
    return ProjectOut.model_validate(project)


@router.get("", response_model=list[ProjectOut])
async def list_projects(
    db: DbSession,
    user: CurrentUser,
    status: str | None = Query(default=None),
) -> list[ProjectOut]:
    projects = await ProjectService(db).list_mine(user, status=status)
    return [ProjectOut.model_validate(p) for p in projects]


@router.get("/{project_id}", response_model=ProjectOut)
async def get_project(project_id: UUID, db: DbSession, user: CurrentUser) -> ProjectOut:
    project = await ProjectService(db).get_accessible(user, project_id)
    return ProjectOut.model_validate(project)


@router.patch("/{project_id}", response_model=ProjectOut)
async def update_project(
    project_id: UUID,
    body: ProjectUpdate,
    db: DbSession,
    user: CurrentUser,
) -> ProjectOut:
    project = await ProjectService(db).update_status(user, project_id, status=body.status)
    return ProjectOut.model_validate(project)
