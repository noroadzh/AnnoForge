from fastapi import APIRouter

from app.api.schemas.auth import LoginRequest, RegisterRequest, TokenResponse, UserOut
from app.core.deps import AppSettings, CurrentUser, DbSession
from app.services.auth_service import AuthService

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/register", response_model=UserOut)
async def register(body: RegisterRequest, db: DbSession, settings: AppSettings) -> UserOut:
    user = await AuthService(db, settings).register(
        email=body.email,
        password=body.password,
        display_name=body.display_name,
    )
    return UserOut.model_validate(user)


@router.post("/login", response_model=TokenResponse)
async def login(body: LoginRequest, db: DbSession, settings: AppSettings) -> TokenResponse:
    token = await AuthService(db, settings).login(email=body.email, password=body.password)
    return TokenResponse(access_token=token)


@router.get("/me", response_model=UserOut)
async def me(user: CurrentUser) -> UserOut:
    return UserOut.model_validate(user)
