from sqlalchemy.ext.asyncio import AsyncSession

from app.core.errors import AppError
from app.core.security import create_access_token, hash_password, verify_password
from app.core.settings import Settings
from app.db.models import User
from app.repositories.user_repo import UserRepository
from app.services.audit_service import AuditService


class AuthService:
    def __init__(self, db: AsyncSession, settings: Settings) -> None:
        self.db = db
        self.settings = settings
        self.users = UserRepository(db)

    async def register(self, *, email: str, password: str, display_name: str) -> User:
        existing = await self.users.get_by_email(email.lower())
        if existing:
            raise AppError("CONFLICT", "Email already registered", status_code=409)
        user = User(
            email=email.lower(),
            password_hash=hash_password(password),
            display_name=display_name or email.split("@")[0],
        )
        await self.users.add(user)
        await self.db.commit()
        await self.db.refresh(user)
        return user

    async def login(self, *, email: str, password: str) -> str:
        normalized = email.lower()
        user = await self.users.get_by_email(normalized)
        if user is None or not verify_password(password, user.password_hash):
            await AuditService(self.db).record(
                actor_id=user.id if user else None,
                action="auth.login_fail",
                resource_type="user",
                resource_id=user.id if user else None,
                meta={"email": normalized},
            )
            await self.db.commit()
            raise AppError("UNAUTHORIZED", "Invalid email or password", status_code=401)
        if not user.is_active:
            await AuditService(self.db).record(
                actor_id=user.id,
                action="auth.login_fail",
                resource_type="user",
                resource_id=user.id,
                meta={"email": normalized, "reason": "disabled"},
            )
            await self.db.commit()
            raise AppError("UNAUTHORIZED", "User is disabled", status_code=401)
        await AuditService(self.db).record(
            actor_id=user.id,
            action="auth.login_ok",
            resource_type="user",
            resource_id=user.id,
            meta={"email": normalized},
        )
        await self.db.commit()
        return create_access_token(user_id=user.id, settings=self.settings)

    async def update_profile(self, user: User, *, display_name: str) -> User:
        name = display_name.strip()
        if not name:
            raise AppError("VALIDATION_ERROR", "display_name required", status_code=422)
        user.display_name = name
        await self.db.commit()
        await self.db.refresh(user)
        return user

    async def change_password(
        self, user: User, *, current_password: str, new_password: str
    ) -> None:
        if not verify_password(current_password, user.password_hash):
            raise AppError("UNAUTHORIZED", "Current password is incorrect", status_code=401)
        user.password_hash = hash_password(new_password)
        await self.db.commit()
