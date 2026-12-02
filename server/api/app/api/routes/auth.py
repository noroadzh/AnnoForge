from fastapi import APIRouter, Response

from app.api.schemas.auth import (
    LoginRequest,
    PasswordChangeRequest,
    RegisterRequest,
    TokenResponse,
    UserOut,
    UserUpdateRequest,
)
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


@router.patch("/me", response_model=UserOut)
async def update_me(
    body: UserUpdateRequest,
    db: DbSession,
    user: CurrentUser,
    settings: AppSettings,
) -> UserOut:
    updated = await AuthService(db, settings).update_profile(
        user, display_name=body.display_name
    )
    return UserOut.model_validate(updated)


@router.post("/me/password", status_code=204)
async def change_password(
    body: PasswordChangeRequest,
    db: DbSession,
    user: CurrentUser,
    settings: AppSettings,
) -> Response:
    await AuthService(db, settings).change_password(
        user,
        current_password=body.current_password,
        new_password=body.new_password,
    )
    return Response(status_code=204)


@router.post("/logout", status_code=204)
async def logout(_user: CurrentUser) -> Response:
    """Stateless JWT logout: client discards the token after this call."""
    return Response(status_code=204)
