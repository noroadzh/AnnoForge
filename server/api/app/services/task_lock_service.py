from __future__ import annotations

from datetime import UTC, datetime, timedelta
from uuid import UUID

from sqlalchemy.ext.asyncio import AsyncSession

from app.core.errors import AppError
from app.db.models import Task, User
from app.repositories.task_repo import TaskRepository
from app.repositories.user_repo import UserRepository
from app.services.project_service import ProjectService

DEFAULT_TTL_SECONDS = 300


class TaskLockService:
    def __init__(self, db: AsyncSession) -> None:
        self.db = db
        self.tasks = TaskRepository(db)
        self.users = UserRepository(db)
        self.projects = ProjectService(db)

    def _now(self) -> datetime:
        return datetime.now(UTC)

    def _is_held(self, task: Task, now: datetime | None = None) -> bool:
        now = now or self._now()
        if task.locked_by is None or task.locked_until is None:
            return False
        until = task.locked_until
        if until.tzinfo is None:
            until = until.replace(tzinfo=UTC)
        return until > now

    async def _holder_email(self, locked_by: UUID | None) -> str | None:
        if locked_by is None:
            return None
        user = await self.users.get_by_id(locked_by)
        return user.email if user else None

    async def _out(self, task: Task, user: User) -> dict:
        held = self._is_held(task)
        locked_by = task.locked_by if held else None
        locked_until = task.locked_until if held else None
        return {
            "task_id": task.id,
            "locked_by": locked_by,
            "locked_until": locked_until,
            "holder_email": await self._holder_email(locked_by),
            "held_by_me": bool(locked_by and locked_by == user.id),
        }

    async def get(self, user: User, task_id: UUID) -> dict:
        task = await self.tasks.get(task_id)
        if task is None:
            raise AppError("NOT_FOUND", "Task not found", status_code=404)
        await self.projects.get_accessible(user, task.project_id)
        return await self._out(task, user)

    async def acquire(
        self, user: User, task_id: UUID, *, ttl_seconds: int = DEFAULT_TTL_SECONDS
    ) -> dict:
        task = await self.tasks.get(task_id)
        if task is None:
            raise AppError("NOT_FOUND", "Task not found", status_code=404)
        await self.projects.require_role(user, task.project_id, "annotator")

        now = self._now()
        if self._is_held(task, now) and task.locked_by != user.id:
            email = await self._holder_email(task.locked_by)
            raise AppError(
                "LOCK_HELD",
                f"Task locked by {email or task.locked_by}",
                status_code=409,
            )

        task.locked_by = user.id
        task.locked_until = now + timedelta(seconds=ttl_seconds)
        await self.db.commit()
        await self.db.refresh(task)
        out = await self._out(task, user)
        await self._emit_lock(task.project_id, out)
        return out

    async def heartbeat(
        self, user: User, task_id: UUID, *, ttl_seconds: int = DEFAULT_TTL_SECONDS
    ) -> dict:
        task = await self.tasks.get(task_id)
        if task is None:
            raise AppError("NOT_FOUND", "Task not found", status_code=404)
        await self.projects.require_role(user, task.project_id, "annotator")

        now = self._now()
        if not self._is_held(task, now) or task.locked_by != user.id:
            raise AppError("LOCK_NOT_HELD", "You do not hold this lock", status_code=409)

        task.locked_until = now + timedelta(seconds=ttl_seconds)
        await self.db.commit()
        await self.db.refresh(task)
        return await self._out(task, user)

    async def release(self, user: User, task_id: UUID, *, force: bool = False) -> dict:
        task = await self.tasks.get(task_id)
        if task is None:
            raise AppError("NOT_FOUND", "Task not found", status_code=404)

        if force:
            await self.projects.require_role(user, task.project_id, "admin")
        else:
            await self.projects.require_role(user, task.project_id, "annotator")
            now = self._now()
            if self._is_held(task, now) and task.locked_by != user.id:
                email = await self._holder_email(task.locked_by)
                raise AppError(
                    "LOCK_HELD",
                    f"Task locked by {email or task.locked_by}",
                    status_code=409,
                )

        task.locked_by = None
        task.locked_until = None
        await self.db.commit()
        await self.db.refresh(task)
        out = await self._out(task, user)
        await self._emit_lock(task.project_id, out)
        return out

    async def _emit_lock(self, project_id: UUID, out: dict) -> None:
        from app.realtime.bus import emit_project_event

        locked_by = out.get("locked_by")
        locked_until = out.get("locked_until")
        await emit_project_event(
            project_id,
            {
                "type": "task.lock",
                "task_id": str(out["task_id"]),
                "locked_by": str(locked_by) if locked_by else None,
                "locked_until": locked_until.isoformat() if locked_until else None,
                "holder_email": out.get("holder_email"),
                "held": bool(locked_by),
            },
        )
