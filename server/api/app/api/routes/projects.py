from uuid import UUID

from fastapi import APIRouter

from app.api.schemas.project import ProjectCreate, ProjectOut
from app.core.deps import CurrentUser, DbSession
from app.services.project_service import ProjectService

router = APIRouter(prefix="/projects", tags=["projects"])


@router.post("", response_model=ProjectOut)
async def create_project(body: ProjectCreate, db: DbSession, user: CurrentUser) -> ProjectOut:
    project = await ProjectService(db).create(user, name=body.name, description=body.description)
    return ProjectOut.model_validate(project)


@router.get("", response_model=list[ProjectOut])
async def list_projects(db: DbSession, user: CurrentUser) -> list[ProjectOut]:
    projects = await ProjectService(db).list_mine(user)
    return [ProjectOut.model_validate(p) for p in projects]


@router.get("/{project_id}", response_model=ProjectOut)
async def get_project(project_id: UUID, db: DbSession, user: CurrentUser) -> ProjectOut:
    project = await ProjectService(db).get_accessible(user, project_id)
    return ProjectOut.model_validate(project)
