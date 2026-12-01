from uuid import UUID

from fastapi import APIRouter

from app.api.schemas.members import MemberAdd, MemberOut, MemberRoleUpdate
from app.core.deps import CurrentUser, DbSession
from app.repositories.user_repo import UserRepository
from app.services.project_service import ProjectService

router = APIRouter(tags=["members"])


async def _to_out(db, membership) -> MemberOut:
    user = await UserRepository(db).get_by_id(membership.user_id)
    return MemberOut(
        user_id=membership.user_id,
        email=user.email if user else "",
        role=membership.role,
    )


@router.get("/projects/{project_id}/members", response_model=list[MemberOut])
async def list_members(project_id: UUID, db: DbSession, user: CurrentUser) -> list[MemberOut]:
    rows = await ProjectService(db).list_members(user, project_id)
    return [await _to_out(db, m) for m in rows]


@router.post("/projects/{project_id}/members", response_model=MemberOut)
async def add_member(
    project_id: UUID, body: MemberAdd, db: DbSession, user: CurrentUser
) -> MemberOut:
    membership = await ProjectService(db).add_member(
        user, project_id, email=body.email, role=body.role
    )
    return await _to_out(db, membership)


@router.patch("/projects/{project_id}/members/{member_user_id}", response_model=MemberOut)
async def update_member(
    project_id: UUID,
    member_user_id: UUID,
    body: MemberRoleUpdate,
    db: DbSession,
    user: CurrentUser,
) -> MemberOut:
    membership = await ProjectService(db).update_member_role(
        user, project_id, member_user_id, role=body.role
    )
    return await _to_out(db, membership)


@router.delete("/projects/{project_id}/members/{member_user_id}", status_code=204)
async def remove_member(
    project_id: UUID, member_user_id: UUID, db: DbSession, user: CurrentUser
) -> None:
    await ProjectService(db).remove_member(user, project_id, member_user_id)
