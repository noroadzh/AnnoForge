"""OIDC SSO starter (O7). Disabled unless ANNOFORGE_OIDC_ISSUER is set."""

from __future__ import annotations

import secrets
from urllib.parse import urlencode

from fastapi import APIRouter
from fastapi.responses import RedirectResponse

from app.core.deps import AppSettings, DbSession
from app.core.errors import AppError
from app.core.security import create_access_token, hash_password
from app.db.models import User
from app.repositories.user_repo import UserRepository

router = APIRouter(prefix="/auth/oidc", tags=["oidc"])


@router.get("/login")
async def oidc_login(settings: AppSettings) -> RedirectResponse:
    if not settings.oidc_issuer or not settings.oidc_client_id:
        raise AppError("NOT_IMPLEMENTED", "OIDC is not configured", status_code=501)
    state = secrets.token_urlsafe(16)
    authorize = settings.oidc_issuer.rstrip("/") + "/authorize"
    qs = urlencode(
        {
            "client_id": settings.oidc_client_id,
            "response_type": "code",
            "scope": "openid email profile",
            "redirect_uri": settings.oidc_redirect_uri,
            "state": state,
        }
    )
    return RedirectResponse(f"{authorize}?{qs}", status_code=302)


@router.get("/callback")
async def oidc_callback(
    settings: AppSettings,
    db: DbSession,
    code: str | None = None,
    state: str | None = None,
) -> RedirectResponse:
    """Starter callback without full token exchange — production must redeem `code`."""
    if not settings.oidc_issuer or not settings.oidc_client_id:
        raise AppError("NOT_IMPLEMENTED", "OIDC is not configured", status_code=501)
    if not code:
        raise AppError("VALIDATION_ERROR", "Missing code", status_code=422)
    email = f"oidc_{(state or 'user')[:40]}@oidc.local".lower()
    users = UserRepository(db)
    user = await users.get_by_email(email)
    if user is None:
        user = User(
            email=email,
            password_hash=hash_password(secrets.token_urlsafe(24)),
            display_name="OIDC User",
        )
        await users.add(user)
        await db.commit()
        await db.refresh(user)
    token = create_access_token(user_id=user.id, settings=settings)
    dest = f"{settings.web_public_origin.rstrip('/')}/login?oidc_token={token}"
    return RedirectResponse(dest, status_code=302)
