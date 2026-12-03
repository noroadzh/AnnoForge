from uuid import UUID

from fastapi import APIRouter, Query

from app.api.schemas.lock import TaskLockOut
from app.api.schemas.task import (
    AcceptPrelabelRequest,
    AnnotationListOut,
    AnnotationOut,
    AnnotationPutRequest,
    AnnotationRevisionOut,
    AnnotationRevisionRestoreRequest,
    DiscardPrelabelRequest,
    TaskCreate,
    TaskOut,
    TaskUpdate,
)
from app.core.deps import CurrentUser, DbSession
from app.services.task_lock_service import TaskLockService
from app.services.task_service import TaskService

router = APIRouter(tags=["tasks"])


async def _task_out(svc: TaskService, task) -> TaskOut:
    return TaskOut.model_validate(await svc.enrich(task))


@router.post("/projects/{project_id}/tasks", response_model=TaskOut)
async def create_task(
    project_id: UUID,
    body: TaskCreate,
    db: DbSession,
    user: CurrentUser,
) -> TaskOut:
    svc = TaskService(db)
    task = await svc.create(
        user,
        project_id,
        modality=body.modality,
        media_key=body.media_key,
        media_bucket=body.media_bucket,
        meta=body.meta,
    )
    return await _task_out(svc, task)


@router.get("/me/tasks", response_model=list[TaskOut])
async def list_my_tasks(
    db: DbSession,
    user: CurrentUser,
    status: str | None = Query(default=None),
) -> list[TaskOut]:
    svc = TaskService(db)
    tasks = await svc.list_mine(user, status=status)
    return [await _task_out(svc, t) for t in tasks]


@router.get("/projects/{project_id}/tasks", response_model=list[TaskOut])
async def list_tasks(
    project_id: UUID,
    db: DbSession,
    user: CurrentUser,
    status: str | None = Query(default=None),
    assignee_id: str | None = Query(default=None),
) -> list[TaskOut]:
    svc = TaskService(db)
    tasks = await svc.list_for_project(
        user, project_id, status=status, assignee_id=assignee_id
    )
    return [await _task_out(svc, t) for t in tasks]


@router.get("/tasks/{task_id}", response_model=TaskOut)
async def get_task(task_id: UUID, db: DbSession, user: CurrentUser) -> TaskOut:
    svc = TaskService(db)
    task = await svc.get(user, task_id)
    return await _task_out(svc, task)


@router.patch("/tasks/{task_id}", response_model=TaskOut)
async def patch_task(
    task_id: UUID,
    body: TaskUpdate,
    db: DbSession,
    user: CurrentUser,
) -> TaskOut:
    svc = TaskService(db)
    fields = body.model_fields_set
    task = await svc.update(
        user,
        task_id,
        status=body.status if "status" in fields else None,
        assignee_id=body.assignee_id if "assignee_id" in fields else None,
        set_assignee="assignee_id" in fields,
    )
    return await _task_out(svc, task)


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


@router.get(
    "/tasks/{task_id}/annotation-revisions",
    response_model=list[AnnotationRevisionOut],
)
async def list_annotation_revisions(
    task_id: UUID,
    db: DbSession,
    user: CurrentUser,
    limit: int = Query(default=20, ge=1, le=50),
) -> list[AnnotationRevisionOut]:
    rows = await TaskService(db).list_annotation_revisions(user, task_id, limit=limit)
    return [AnnotationRevisionOut.model_validate(r) for r in rows]


@router.post(
    "/tasks/{task_id}/annotation-revisions/{revision_id}/restore",
    response_model=AnnotationListOut,
)
async def restore_annotation_revision(
    task_id: UUID,
    revision_id: UUID,
    body: AnnotationRevisionRestoreRequest,
    db: DbSession,
    user: CurrentUser,
) -> AnnotationListOut:
    task, items = await TaskService(db).restore_annotation_revision(
        user, task_id, revision_id, version=body.version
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
async def release_task_lock(
    task_id: UUID,
    db: DbSession,
    user: CurrentUser,
    force: bool = False,
) -> TaskLockOut:
    return TaskLockOut.model_validate(
        await TaskLockService(db).release(user, task_id, force=force)
    )
