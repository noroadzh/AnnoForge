from uuid import UUID

from sqlalchemy import delete, select, update
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.errors import AppError
from app.core.roles import ALLOWED_ROLES, role_at_least
from app.db.models import (
    Annotation,
    AnnotationRevision,
    AuditEvent,
    LabelSchema,
    Membership,
    PreLabelJob,
    Project,
    Task,
    User,
)
from app.repositories.project_repo import ProjectRepository
from app.repositories.user_repo import UserRepository
from app.services.audit_service import AuditService


class ProjectService:
    def __init__(self, db: AsyncSession) -> None:
        self.db = db
        self.projects = ProjectRepository(db)
        self.users = UserRepository(db)

    async def create(self, user: User, *, name: str, description: str) -> Project:
        project = Project(name=name, description=description, created_by=user.id)
        membership = Membership(project=project, user_id=user.id, role="admin")
        await self.projects.add(project, membership)
        await self.db.commit()
        await self.db.refresh(project)
        return project

    ALLOWED_STATUSES = frozenset({"active", "archived"})

    async def list_mine(self, user: User, *, status: str | None = None) -> list[Project]:
        if status is not None and status not in self.ALLOWED_STATUSES:
            raise AppError("VALIDATION_ERROR", f"Invalid status: {status}", status_code=422)
        return await self.projects.list_for_user(user.id, status=status)

    async def update_status(self, user: User, project_id: UUID, *, status: str) -> Project:
        if status not in self.ALLOWED_STATUSES:
            raise AppError("VALIDATION_ERROR", f"Invalid status: {status}", status_code=422)
        await self.require_role(user, project_id, "admin")
        project = await self.projects.get(project_id)
        assert project is not None
        previous = project.status
        project.status = status
        if status == "archived" and previous != "archived":
            await AuditService(self.db).record(
                actor_id=user.id,
                action="project.archive",
                project_id=project_id,
                meta={"from": previous, "to": status},
            )
        await self.db.commit()
        await self.db.refresh(project)
        return project

    async def get_accessible(self, user: User, project_id: UUID) -> Project:
        project = await self.projects.get(project_id)
        if project is None:
            raise AppError("NOT_FOUND", "Project not found", status_code=404)
        membership = await self.projects.get_membership(project_id, user.id)
        if membership is None:
            raise AppError("FORBIDDEN", "No access to project", status_code=403)
        return project

    async def require_role(self, user: User, project_id: UUID, minimum: str) -> Membership:
        await self.get_accessible(user, project_id)
        membership = await self.projects.get_membership(project_id, user.id)
        assert membership is not None
        if not role_at_least(membership.role, minimum):
            raise AppError("FORBIDDEN", f"Requires role {minimum} or higher", status_code=403)
        return membership

    async def list_members(self, user: User, project_id: UUID) -> list[Membership]:
        await self.require_role(user, project_id, "viewer")
        return await self.projects.list_memberships(project_id)

    async def add_member(self, user: User, project_id: UUID, *, email: str, role: str) -> Membership:
        await self.require_role(user, project_id, "admin")
        if role not in ALLOWED_ROLES:
            raise AppError("VALIDATION_ERROR", f"Invalid role: {role}", status_code=422)
        target = await self.users.get_by_email(email.lower())
        if target is None:
            raise AppError("NOT_FOUND", "User not found for email", status_code=404)
        existing = await self.projects.get_membership(project_id, target.id)
        if existing:
            raise AppError("CONFLICT", "User already a member", status_code=409)
        membership = Membership(project_id=project_id, user_id=target.id, role=role)
        await self.projects.add_membership(membership)
        await AuditService(self.db).record(
            actor_id=user.id,
            action="member.add",
            project_id=project_id,
            resource_type="user",
            resource_id=target.id,
            meta={"email": target.email, "role": role},
        )
        await self.db.commit()
        await self.db.refresh(membership)
        return membership

    async def update_member_role(
        self, user: User, project_id: UUID, member_user_id: UUID, *, role: str
    ) -> Membership:
        await self.require_role(user, project_id, "admin")
        if role not in ALLOWED_ROLES:
            raise AppError("VALIDATION_ERROR", f"Invalid role: {role}", status_code=422)
        membership = await self.projects.get_membership(project_id, member_user_id)
        if membership is None:
            raise AppError("NOT_FOUND", "Membership not found", status_code=404)
        membership.role = role
        await AuditService(self.db).record(
            actor_id=user.id,
            action="member.role",
            project_id=project_id,
            resource_type="user",
            resource_id=member_user_id,
            meta={"role": role},
        )
        await self.db.commit()
        await self.db.refresh(membership)
        return membership

    async def remove_member(self, user: User, project_id: UUID, member_user_id: UUID) -> None:
        await self.require_role(user, project_id, "admin")
        if member_user_id == user.id:
            raise AppError("VALIDATION_ERROR", "Cannot remove yourself", status_code=422)
        membership = await self.projects.get_membership(project_id, member_user_id)
        if membership is None:
            raise AppError("NOT_FOUND", "Membership not found", status_code=404)
        await self.projects.delete_membership(membership)
        await AuditService(self.db).record(
            actor_id=user.id,
            action="member.remove",
            project_id=project_id,
            resource_type="user",
            resource_id=member_user_id,
            meta={},
        )
        await self.db.commit()

    async def delete(self, user: User, project_id: UUID) -> None:
        await self.require_role(user, project_id, "admin")
        project = await self.projects.get(project_id)
        assert project is not None
        await AuditService(self.db).record(
            actor_id=user.id,
            action="project.delete",
            project_id=project_id,
            meta={"name": project.name, "project_id": str(project_id)},
        )
        task_ids = list(
            (
                await self.db.execute(select(Task.id).where(Task.project_id == project_id))
            ).scalars().all()
        )
        if task_ids:
            await self.db.execute(
                delete(AnnotationRevision).where(AnnotationRevision.task_id.in_(task_ids))
            )
            await self.db.execute(delete(Annotation).where(Annotation.task_id.in_(task_ids)))
            await self.db.execute(delete(Task).where(Task.project_id == project_id))
        await self.db.execute(
            delete(AnnotationRevision).where(AnnotationRevision.project_id == project_id)
        )
        await self.db.execute(delete(Membership).where(Membership.project_id == project_id))
        await self.db.execute(delete(LabelSchema).where(LabelSchema.project_id == project_id))
        await self.db.execute(delete(PreLabelJob).where(PreLabelJob.project_id == project_id))
        await self.db.execute(
            update(AuditEvent)
            .where(AuditEvent.project_id == project_id)
            .values(project_id=None)
        )
        await self.projects.delete_project(project)
        await self.db.commit()
