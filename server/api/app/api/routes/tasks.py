from uuid import UUID

from fastapi import APIRouter

from app.api.schemas.task import (
    AnnotationListOut,
    AnnotationOut,
    AnnotationPutRequest,
    TaskCreate,
    TaskOut,
)
from app.core.deps import CurrentUser, DbSession
from app.services.task_service import TaskService

router = APIRouter(tags=["tasks"])


@router.post("/projects/{project_id}/tasks", response_model=TaskOut)
async def create_task(
    project_id: UUID,
    body: TaskCreate,
    db: DbSession,
    user: CurrentUser,
) -> TaskOut:
    task = await TaskService(db).create(
        user,
        project_id,
        modality=body.modality,
        media_key=body.media_key,
        media_bucket=body.media_bucket,
        meta=body.meta,
    )
    return TaskOut.model_validate(task)


@router.get("/projects/{project_id}/tasks", response_model=list[TaskOut])
async def list_tasks(project_id: UUID, db: DbSession, user: CurrentUser) -> list[TaskOut]:
    tasks = await TaskService(db).list_for_project(user, project_id)
    return [TaskOut.model_validate(t) for t in tasks]


@router.get("/tasks/{task_id}", response_model=TaskOut)
async def get_task(task_id: UUID, db: DbSession, user: CurrentUser) -> TaskOut:
    task = await TaskService(db).get(user, task_id)
    return TaskOut.model_validate(task)


@router.get("/tasks/{task_id}/annotations", response_model=AnnotationListOut)
async def get_annotations(task_id: UUID, db: DbSession, user: CurrentUser) -> AnnotationListOut:
    task, items = await TaskService(db).get_annotations(user, task_id)
    return AnnotationListOut(
        version=task.annotation_version,
        items=[AnnotationOut.model_validate(a) for a in items],
    )


@router.put("/tasks/{task_id}/annotations", response_model=AnnotationListOut)
async def put_annotations(
    task_id: UUID,
    body: AnnotationPutRequest,
    db: DbSession,
    user: CurrentUser,
) -> AnnotationListOut:
    task, items = await TaskService(db).replace_annotations(
        user,
        task_id,
        version=body.version,
        items=[item.model_dump() for item in body.items],
    )
    return AnnotationListOut(
        version=task.annotation_version,
        items=[AnnotationOut.model_validate(a) for a in items],
    )
