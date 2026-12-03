from typing import Any
from uuid import UUID, uuid4

from sqlalchemy.ext.asyncio import AsyncSession

from app.core.errors import AppError
from sqlalchemy import select

from app.db.models import Annotation, AnnotationRevision, Task, User
from app.repositories.task_repo import TaskRepository
from app.repositories.user_repo import UserRepository
from app.services.audit_service import AuditService
from app.services.project_service import ProjectService


class TaskService:
    def __init__(self, db: AsyncSession) -> None:
        self.db = db
        self.tasks = TaskRepository(db)
        self.projects = ProjectService(db)
        self.users = UserRepository(db)

    async def enrich(self, task: Task) -> dict[str, Any]:
        email: str | None = None
        if task.assignee_id is not None:
            user = await self.users.get_by_id(task.assignee_id)
            email = user.email if user else None
        return {
            "id": task.id,
            "project_id": task.project_id,
            "modality": task.modality,
            "status": task.status,
            "media_key": task.media_key,
            "media_bucket": task.media_bucket,
            "meta_json": task.meta_json,
            "annotation_version": task.annotation_version,
            "assignee_id": task.assignee_id,
            "assignee_email": email,
        }

    async def create(
        self,
        user: User,
        project_id: UUID,
        *,
        modality: str,
        media_key: str,
        media_bucket: str,
        meta: dict[str, Any],
    ) -> Task:
        await self.projects.require_role(user, project_id, "annotator")
        task = Task(
            project_id=project_id,
            modality=modality,
            media_key=media_key,
            media_bucket=media_bucket,
            meta_json=meta,
            status="ready",
        )
        await self.tasks.add(task)
        await self.db.commit()
        await self.db.refresh(task)
        return task

    ALLOWED_STATUSES = frozenset(
        {"ready", "in_progress", "prelabeled", "submitted", "accepted", "rejected"}
    )

    async def list_for_project(
        self,
        user: User,
        project_id: UUID,
        *,
        status: str | None = None,
        assignee_id: UUID | str | None = None,
    ) -> list[Task]:
        await self.projects.get_accessible(user, project_id)
        if status and status not in self.ALLOWED_STATUSES:
            raise AppError("VALIDATION_ERROR", f"Invalid status filter: {status}", status_code=422)
        resolved: UUID | None = None
        if assignee_id is not None:
            if assignee_id == "me":
                resolved = user.id
            else:
                resolved = UUID(str(assignee_id))
        return await self.tasks.list_by_project(
            project_id, status=status, assignee_id=resolved
        )

    async def list_mine(
        self, user: User, *, status: str | None = None
    ) -> list[Task]:
        if status and status not in self.ALLOWED_STATUSES:
            raise AppError("VALIDATION_ERROR", f"Invalid status filter: {status}", status_code=422)
        tasks = await self.tasks.list_assigned_to(user.id, status=status)
        # Drop tasks for projects the user no longer belongs to
        accessible: list[Task] = []
        for task in tasks:
            membership = await self.projects.projects.get_membership(
                task.project_id, user.id
            )
            if membership is not None:
                accessible.append(task)
        return accessible

    async def project_stats(self, user: User, project_id: UUID) -> dict[str, Any]:
        await self.projects.get_accessible(user, project_id)
        tasks = await self.tasks.list_by_project(project_id)
        by_status: dict[str, int] = {}
        assignee_counts: dict[str | None, int] = {}
        for task in tasks:
            by_status[task.status] = by_status.get(task.status, 0) + 1
            key = str(task.assignee_id) if task.assignee_id else None
            assignee_counts[key] = assignee_counts.get(key, 0) + 1
        by_assignee: list[dict[str, Any]] = []
        for aid, count in sorted(
            assignee_counts.items(), key=lambda x: (-x[1], x[0] or "")
        ):
            email = None
            if aid is not None:
                u = await self.users.get_by_id(UUID(aid))
                email = u.email if u else None
            by_assignee.append(
                {
                    "assignee_id": aid,
                    "assignee_email": email,
                    "count": count,
                }
            )
        return {
            "project_id": str(project_id),
            "total": len(tasks),
            "by_status": by_status,
            "by_assignee": by_assignee,
        }

    async def get(self, user: User, task_id: UUID) -> Task:
        task = await self.tasks.get(task_id)
        if task is None:
            raise AppError("NOT_FOUND", "Task not found", status_code=404)
        await self.projects.get_accessible(user, task.project_id)
        return task

    REVIEW_STATUSES = frozenset({"accepted", "rejected"})

    async def _notify_task_change(
        self,
        task: Task,
        *,
        assigned: bool,
        review_status: str | None,
    ) -> None:
        from app.services.email_service import EmailService

        mail = EmailService()
        if assigned and task.assignee_id is not None:
            assignee = await self.users.get_by_id(task.assignee_id)
            if assignee and assignee.email:
                mail.send(
                    to=assignee.email,
                    subject=f"[AnnoForge] Task assigned ({task.id})",
                    body=f"You were assigned task {task.id} in project {task.project_id}.",
                )
        if review_status and task.assignee_id is not None:
            assignee = await self.users.get_by_id(task.assignee_id)
            if assignee and assignee.email:
                mail.send(
                    to=assignee.email,
                    subject=f"[AnnoForge] Task {review_status} ({task.id})",
                    body=f"Task {task.id} was marked {review_status}.",
                )

    async def update_status(self, user: User, task_id: UUID, *, status: str) -> Task:
        return await self.update(
            user, task_id, status=status, assignee_id=None, set_assignee=False
        )

    async def update(
        self,
        user: User,
        task_id: UUID,
        *,
        status: str | None = None,
        assignee_id: UUID | None = None,
        set_assignee: bool = False,
    ) -> Task:
        task = await self.get(user, task_id)
        changed = False

        if status is not None:
            if status not in self.ALLOWED_STATUSES:
                raise AppError("VALIDATION_ERROR", f"Invalid status: {status}", status_code=422)
            if status in self.REVIEW_STATUSES:
                await self.projects.require_role(user, task.project_id, "admin")
            else:
                await self.projects.require_role(user, task.project_id, "annotator")
            task.status = status
            changed = True

        if set_assignee:
            await self.projects.require_role(user, task.project_id, "admin")
            if assignee_id is not None:
                membership = await self.projects.projects.get_membership(
                    task.project_id, assignee_id
                )
                if membership is None:
                    raise AppError(
                        "VALIDATION_ERROR",
                        "Assignee must be a project member",
                        status_code=422,
                    )
            task.assignee_id = assignee_id
            changed = True

        if not changed:
            raise AppError("VALIDATION_ERROR", "No updates provided", status_code=422)

        if set_assignee:
            await AuditService(self.db).record(
                actor_id=user.id,
                action="task.assign",
                project_id=task.project_id,
                resource_type="task",
                resource_id=task.id,
                meta={
                    "assignee_id": str(task.assignee_id) if task.assignee_id else None,
                },
            )
        if status is not None and status in self.REVIEW_STATUSES:
            await AuditService(self.db).record(
                actor_id=user.id,
                action="task.status",
                project_id=task.project_id,
                resource_type="task",
                resource_id=task.id,
                meta={"status": status},
            )

        await self.db.commit()
        await self.db.refresh(task)
        await self._notify_task_change(
            task,
            assigned=set_assignee,
            review_status=status if status in self.REVIEW_STATUSES else None,
        )
        from app.realtime.bus import emit_project_event

        await emit_project_event(
            task.project_id,
            {
                "type": "task.updated",
                "task_id": str(task.id),
                "status": task.status,
                "assignee_id": str(task.assignee_id) if task.assignee_id else None,
            },
        )
        return task

    async def accept_prelabel(
        self, user: User, task_id: UUID, *, annotation_ids: list[UUID] | None = None
    ) -> tuple[Task, list[Annotation]]:
        task = await self.tasks.get_with_annotations(task_id)
        if task is None:
            raise AppError("NOT_FOUND", "Task not found", status_code=404)
        await self.projects.require_role(user, task.project_id, "annotator")

        id_set = set(annotation_ids) if annotation_ids else None
        changed = False
        for ann in task.annotations:
            if ann.status != "candidate":
                continue
            if id_set is not None and ann.id not in id_set:
                continue
            ann.status = "draft"
            ann.source = "human"
            changed = True
        if not changed:
            raise AppError("VALIDATION_ERROR", "No candidate annotations to accept", status_code=422)
        task.annotation_version += 1
        await self.db.commit()
        refreshed = await self.tasks.get_with_annotations(task_id)
        assert refreshed is not None
        return refreshed, list(refreshed.annotations)

    async def discard_prelabel(
        self, user: User, task_id: UUID, *, annotation_ids: list[UUID] | None = None
    ) -> tuple[Task, list[Annotation]]:
        task = await self.tasks.get_with_annotations(task_id)
        if task is None:
            raise AppError("NOT_FOUND", "Task not found", status_code=404)
        await self.projects.require_role(user, task.project_id, "annotator")

        id_set = set(annotation_ids) if annotation_ids else None
        to_remove = [
            ann
            for ann in list(task.annotations)
            if ann.status == "candidate" and (id_set is None or ann.id in id_set)
        ]
        if not to_remove:
            raise AppError(
                "VALIDATION_ERROR",
                "No candidate annotations to discard",
                status_code=422,
            )
        for ann in to_remove:
            task.annotations.remove(ann)
        task.annotation_version += 1
        await self.db.commit()
        refreshed = await self.tasks.get_with_annotations(task_id)
        assert refreshed is not None
        return refreshed, list(refreshed.annotations)

    async def get_annotations(self, user: User, task_id: UUID) -> tuple[Task, list[Annotation]]:
        task = await self.tasks.get_with_annotations(task_id)
        if task is None:
            raise AppError("NOT_FOUND", "Task not found", status_code=404)
        await self.projects.get_accessible(user, task.project_id)
        return task, list(task.annotations)

    async def replace_annotations(
        self,
        user: User,
        task_id: UUID,
        *,
        version: int,
        items: list[dict[str, Any]],
    ) -> tuple[Task, list[Annotation]]:
        task = await self.tasks.get_with_annotations(task_id)
        if task is None:
            raise AppError("NOT_FOUND", "Task not found", status_code=404)
        await self.projects.require_role(user, task.project_id, "annotator")
        if version != task.annotation_version:
            raise AppError("VERSION_CONFLICT", "Annotation version conflict", status_code=409)

        new_rows: list[Annotation] = []
        for item in items:
            new_rows.append(
                Annotation(
                    id=item.get("id") or uuid4(),
                    task_id=task.id,
                    label_id=item.get("label_id") or "",
                    ann_type=item["ann_type"],
                    payload_json=item.get("payload") or {},
                    source=item.get("source") or "human",
                    model_name=item.get("model_name"),
                    status=item.get("status") or "draft",
                )
            )
        await self.tasks.replace_annotations(task, new_rows)
        snapshot = [
            {
                "id": str(a.id),
                "label_id": a.label_id,
                "ann_type": a.ann_type,
                "payload": a.payload_json,
                "source": a.source,
                "model_name": a.model_name,
                "status": a.status,
            }
            for a in new_rows
        ]
        self.db.add(
            AnnotationRevision(
                task_id=task.id,
                project_id=task.project_id,
                version=task.annotation_version,
                actor_id=user.id,
                items_json=snapshot,
            )
        )
        await self.db.commit()
        refreshed = await self.tasks.get_with_annotations(task_id)
        assert refreshed is not None
        from app.realtime.bus import emit_project_event

        await emit_project_event(
            refreshed.project_id,
            {"type": "annotation.updated", "task_id": str(refreshed.id), "version": refreshed.annotation_version},
        )
        return refreshed, list(refreshed.annotations)

    async def list_annotation_revisions(
        self, user: User, task_id: UUID, *, limit: int = 20
    ) -> list[AnnotationRevision]:
        task = await self.tasks.get(task_id)
        if task is None:
            raise AppError("NOT_FOUND", "Task not found", status_code=404)
        await self.projects.get_accessible(user, task.project_id)
        capped = max(1, min(limit, 50))
        stmt = (
            select(AnnotationRevision)
            .where(AnnotationRevision.task_id == task_id)
            .order_by(AnnotationRevision.version.desc())
            .limit(capped)
        )
        return list((await self.db.execute(stmt)).scalars().all())

    async def restore_annotation_revision(
        self,
        user: User,
        task_id: UUID,
        revision_id: UUID,
        *,
        version: int,
    ) -> tuple[Task, list[Annotation]]:
        task = await self.tasks.get(task_id)
        if task is None:
            raise AppError("NOT_FOUND", "Task not found", status_code=404)
        await self.projects.require_role(user, task.project_id, "annotator")
        revision = await self.db.get(AnnotationRevision, revision_id)
        if revision is None or revision.task_id != task_id:
            raise AppError("NOT_FOUND", "Revision not found", status_code=404)
        items: list[dict[str, Any]] = []
        for raw in revision.items_json or []:
            if not isinstance(raw, dict):
                continue
            payload = raw.get("payload")
            if payload is None and isinstance(raw.get("payload_json"), dict):
                payload = raw["payload_json"]
            raw_id = raw.get("id")
            parsed_id: UUID | None = None
            if raw_id is not None:
                try:
                    parsed_id = raw_id if isinstance(raw_id, UUID) else UUID(str(raw_id))
                except (TypeError, ValueError):
                    parsed_id = None
            items.append(
                {
                    "id": parsed_id,
                    "label_id": raw.get("label_id") or "",
                    "ann_type": raw["ann_type"],
                    "payload": payload if isinstance(payload, dict) else {},
                    "source": raw.get("source") or "human",
                    "model_name": raw.get("model_name"),
                    "status": raw.get("status") or "draft",
                }
            )
        result = await self.replace_annotations(
            user, task_id, version=version, items=items
        )
        restored_task = result[0]
        await AuditService(self.db).record(
            actor_id=user.id,
            action="annotation.restore",
            project_id=restored_task.project_id,
            resource_type="task",
            resource_id=restored_task.id,
            meta={"revision_id": str(revision_id)},
        )
        await self.db.commit()
        return result
