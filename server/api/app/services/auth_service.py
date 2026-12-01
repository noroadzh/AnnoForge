from sqlalchemy.ext.asyncio import AsyncSession

from app.core.errors import AppError
from app.core.security import create_access_token, hash_password, verify_password
from app.core.settings import Settings
from app.db.models import User
from app.repositories.user_repo import UserRepository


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
        user = await self.users.get_by_email(email.lower())
        if user is None or not verify_password(password, user.password_hash):
            raise AppError("UNAUTHORIZED", "Invalid email or password", status_code=401)
        return create_access_token(user_id=user.id, settings=self.settings)
