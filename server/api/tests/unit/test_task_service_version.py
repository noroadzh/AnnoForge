"""Unit tests for TaskService annotation version — spec: task-annotation."""

from uuid import uuid4

import pytest

from app.core.errors import AppError
from app.core.security import hash_password
from app.db.models import Membership, Project, Task, User
from app.services.task_service import TaskService


async def _seed(db_session) -> tuple[User, Task]:
    user = User(
        email=f"{uuid4().hex[:8]}@example.com",
        password_hash=hash_password("x"),
        display_name="u",
    )
    db_session.add(user)
    await db_session.flush()
    project = Project(name="p", description="", created_by=user.id)
    db_session.add(project)
    await db_session.flush()
    db_session.add(Membership(project_id=project.id, user_id=user.id, role="admin"))
    task = Task(project_id=project.id, modality="image", media_key="a.jpg", status="ready")
    db_session.add(task)
    await db_session.commit()
    await db_session.refresh(user)
    await db_session.refresh(task)
    return user, task


@pytest.mark.asyncio
async def test_replace_annotations_bumps_version(db_session) -> None:
    # U-ANN-01
    user, task = await _seed(db_session)
    svc = TaskService(db_session)
    updated, items = await svc.replace_annotations(
        user,
        task.id,
        version=0,
        items=[
            {
                "ann_type": "bbox",
                "label_id": "car",
                "payload": {"x": 1, "y": 2, "w": 3, "h": 4},
                "status": "draft",
            }
        ],
    )
    assert updated.annotation_version == 1
    assert len(items) == 1
    assert items[0].ann_type == "bbox"


@pytest.mark.asyncio
async def test_replace_annotations_version_conflict(db_session) -> None:
    # U-ANN-02
    user, task = await _seed(db_session)
    svc = TaskService(db_session)
    await svc.replace_annotations(user, task.id, version=0, items=[])
    with pytest.raises(AppError) as exc:
        await svc.replace_annotations(user, task.id, version=0, items=[])
    assert exc.value.code == "VERSION_CONFLICT"
    assert exc.value.status_code == 409
