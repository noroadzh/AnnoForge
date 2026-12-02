from uuid import UUID

from fastapi import APIRouter, Query

from app.api.schemas.lock import TaskLockOut
from app.api.schemas.task import (
    AcceptPrelabelRequest,
    AnnotationListOut,
    AnnotationOut,
    AnnotationPutRequest,
    DiscardPrelabelRequest,
    TaskCreate,
    TaskOut,
    TaskStatusUpdate,
)
from app.core.deps import CurrentUser, DbSession
from app.services.task_lock_service import TaskLockService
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
async def list_tasks(
    project_id: UUID,
    db: DbSession,
    user: CurrentUser,
    status: str | None = Query(default=None),
) -> list[TaskOut]:
    tasks = await TaskService(db).list_for_project(user, project_id, status=status)
    return [TaskOut.model_validate(t) for t in tasks]


@router.get("/tasks/{task_id}", response_model=TaskOut)
async def get_task(task_id: UUID, db: DbSession, user: CurrentUser) -> TaskOut:
    task = await TaskService(db).get(user, task_id)
    return TaskOut.model_validate(task)


@router.patch("/tasks/{task_id}", response_model=TaskOut)
async def patch_task(
    task_id: UUID,
    body: TaskStatusUpdate,
    db: DbSession,
    user: CurrentUser,
) -> TaskOut:
    task = await TaskService(db).update_status(user, task_id, status=body.status)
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


@router.post("/tasks/{task_id}/annotations/accept-prelabel", response_model=AnnotationListOut)
async def accept_prelabel(
    task_id: UUID,
    db: DbSession,
    user: CurrentUser,
    body: AcceptPrelabelRequest | None = None,
) -> AnnotationListOut:
    ids = body.annotation_ids if body else None
    task, items = await TaskService(db).accept_prelabel(user, task_id, annotation_ids=ids)
    return AnnotationListOut(
        version=task.annotation_version,
        items=[AnnotationOut.model_validate(a) for a in items],
    )


@router.post("/tasks/{task_id}/annotations/discard-prelabel", response_model=AnnotationListOut)
async def discard_prelabel(
    task_id: UUID,
    db: DbSession,
    user: CurrentUser,
    body: DiscardPrelabelRequest | None = None,
) -> AnnotationListOut:
    ids = body.annotation_ids if body else None
    task, items = await TaskService(db).discard_prelabel(user, task_id, annotation_ids=ids)
    return AnnotationListOut(
        version=task.annotation_version,
        items=[AnnotationOut.model_validate(a) for a in items],
    )


@router.get("/tasks/{task_id}/lock", response_model=TaskLockOut)
async def get_task_lock(task_id: UUID, db: DbSession, user: CurrentUser) -> TaskLockOut:
    return TaskLockOut.model_validate(await TaskLockService(db).get(user, task_id))


@router.post("/tasks/{task_id}/lock", response_model=TaskLockOut)
async def acquire_task_lock(task_id: UUID, db: DbSession, user: CurrentUser) -> TaskLockOut:
    return TaskLockOut.model_validate(await TaskLockService(db).acquire(user, task_id))


@router.post("/tasks/{task_id}/lock/heartbeat", response_model=TaskLockOut)
async def heartbeat_task_lock(task_id: UUID, db: DbSession, user: CurrentUser) -> TaskLockOut:
    return TaskLockOut.model_validate(await TaskLockService(db).heartbeat(user, task_id))


@router.delete("/tasks/{task_id}/lock", response_model=TaskLockOut)
async def release_task_lock(task_id: UUID, db: DbSession, user: CurrentUser) -> TaskLockOut:
    return TaskLockOut.model_validate(await TaskLockService(db).release(user, task_id))
