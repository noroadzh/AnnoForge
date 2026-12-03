"""OIDC SSO (1.0): discovery + authorization code + PKCE."""

from __future__ import annotations

import secrets

from fastapi import APIRouter
from fastapi.responses import RedirectResponse

from app.core.deps import AppSettings, DbSession
from app.core.errors import AppError
from app.core.security import create_access_token, hash_password
from app.db.models import User
from app.repositories.user_repo import UserRepository
from app.services.audit_service import AuditService
from app.services.oidc_service import OidcService

router = APIRouter(prefix="/auth/oidc", tags=["oidc"])


@router.get("/login")
async def oidc_login(settings: AppSettings) -> RedirectResponse:
    service = OidcService(settings)
    url = await service.authorization_redirect_url()
    return RedirectResponse(url, status_code=302)


@router.get("/callback")
async def oidc_callback(
    settings: AppSettings,
    db: DbSession,
    code: str | None = None,
    state: str | None = None,
) -> RedirectResponse:
    service = OidcService(settings)
    service.require_configured()
    try:
        if not code:
            raise AppError("VALIDATION_ERROR", "Missing code", status_code=422)
        if not state:
            raise AppError("VALIDATION_ERROR", "Missing state", status_code=422)

        code_verifier = service.parse_state(state)
        discovery = await service.discover()
        tokens = await service.exchange_code(
            code=code, code_verifier=code_verifier, discovery=discovery
        )
        email = await service.email_from_tokens(
            tokens.get("id_token") if isinstance(tokens.get("id_token"), str) else None,
            tokens.get("access_token") if isinstance(tokens.get("access_token"), str) else None,
            discovery.get("userinfo_endpoint")
            if isinstance(discovery.get("userinfo_endpoint"), str)
            else None,
            jwks_uri=discovery.get("jwks_uri")
            if isinstance(discovery.get("jwks_uri"), str)
            else None,
            audience=settings.oidc_client_id,
            issuer=discovery.get("issuer")
            if isinstance(discovery.get("issuer"), str)
            else settings.oidc_issuer.rstrip("/"),
        )
    except AppError as exc:
        await AuditService(db).record(
            actor_id=None,
            action="auth.oidc_fail",
            resource_type="auth",
            meta={"error": exc.message, "code": exc.code},
        )
        await db.commit()
        raise

    users = UserRepository(db)
    user = await users.get_by_email(email)
    if user is None:
        user = User(
            email=email,
            password_hash=hash_password(secrets.token_urlsafe(24)),
            display_name=email.split("@")[0],
        )
        await users.add(user)
        await db.commit()
        await db.refresh(user)
    elif not user.is_active:
        await AuditService(db).record(
            actor_id=user.id,
            action="auth.oidc_fail",
            resource_type="user",
            resource_id=user.id,
            meta={"email": email, "reason": "disabled"},
        )
        await db.commit()
        raise AppError("UNAUTHORIZED", "User is disabled", status_code=401)

    token = create_access_token(user_id=user.id, settings=settings)
    dest = f"{settings.web_public_origin.rstrip('/')}/login?oidc_token={token}"
    return RedirectResponse(dest, status_code=302)
