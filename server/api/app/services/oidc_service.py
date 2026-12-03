"""OIDC authorization-code + PKCE (S256) helpers."""

from __future__ import annotations

import base64
import hashlib
import logging
import secrets
from datetime import UTC, datetime, timedelta
from typing import Any
from urllib.parse import urlencode

import httpx
import jwt

from app.core.errors import AppError
from app.core.settings import Settings

logger = logging.getLogger("annoforge.oidc")

STATE_PURPOSE = "oidc_pkce"
STATE_TTL_SECONDS = 600
HTTP_TIMEOUT = 30.0


class OidcService:
    def __init__(
        self,
        settings: Settings,
        http_client: httpx.AsyncClient | None = None,
    ) -> None:
        self.settings = settings
        self._http = http_client

    def configured(self) -> bool:
        return bool(self.settings.oidc_issuer.strip() and self.settings.oidc_client_id.strip())

    def require_configured(self) -> None:
        if not self.configured():
            raise AppError("NOT_IMPLEMENTED", "OIDC is not configured", status_code=501)

    @staticmethod
    def make_pkce_pair() -> tuple[str, str]:
        """Return (code_verifier, code_challenge) for S256."""
        verifier = secrets.token_urlsafe(64)
        digest = hashlib.sha256(verifier.encode("ascii")).digest()
        challenge = base64.urlsafe_b64encode(digest).decode("ascii").rstrip("=")
        return verifier, challenge

    def pack_state(self, code_verifier: str, *, ttl_seconds: int = STATE_TTL_SECONDS) -> str:
        """HMAC-signed blob (JWT) carrying code_verifier + exp — no Redis required."""
        exp = datetime.now(UTC) + timedelta(seconds=ttl_seconds)
        return jwt.encode(
            {
                "purpose": STATE_PURPOSE,
                "code_verifier": code_verifier,
                "exp": exp,
            },
            self.settings.jwt_secret,
            algorithm="HS256",
        )

    def parse_state(self, state: str) -> str:
        try:
            payload = jwt.decode(state, self.settings.jwt_secret, algorithms=["HS256"])
        except jwt.PyJWTError as exc:
            raise AppError("VALIDATION_ERROR", "Invalid OIDC state", status_code=422) from exc
        if payload.get("purpose") != STATE_PURPOSE or not payload.get("code_verifier"):
            raise AppError("VALIDATION_ERROR", "Invalid OIDC state", status_code=422)
        return str(payload["code_verifier"])

    async def discover(self, issuer: str | None = None) -> dict[str, Any]:
        base = (issuer or self.settings.oidc_issuer).rstrip("/")
        url = f"{base}/.well-known/openid-configuration"
        resp = await self._request("GET", url)
        resp.raise_for_status()
        data = resp.json()
        if not isinstance(data, dict):
            raise AppError("BAD_GATEWAY", "Invalid OIDC discovery document", status_code=502)
        return data

    async def authorization_redirect_url(self) -> str:
        self.require_configured()
        discovery = await self.discover()
        authorize = discovery.get("authorization_endpoint")
        if not authorize:
            raise AppError(
                "BAD_GATEWAY",
                "OIDC discovery missing authorization_endpoint",
                status_code=502,
            )
        verifier, challenge = self.make_pkce_pair()
        state = self.pack_state(verifier)
        qs = urlencode(
            {
                "client_id": self.settings.oidc_client_id,
                "response_type": "code",
                "scope": "openid email profile",
                "redirect_uri": self.settings.oidc_redirect_uri,
                "state": state,
                "code_challenge": challenge,
                "code_challenge_method": "S256",
            }
        )
        return f"{authorize}?{qs}"

    async def exchange_code(
        self,
        *,
        code: str,
        code_verifier: str,
        discovery: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        self.require_configured()
        meta = discovery or await self.discover()
        token_endpoint = meta.get("token_endpoint")
        if not token_endpoint:
            raise AppError(
                "BAD_GATEWAY",
                "OIDC discovery missing token_endpoint",
                status_code=502,
            )
        data = {
            "grant_type": "authorization_code",
            "code": code,
            "redirect_uri": self.settings.oidc_redirect_uri,
            "client_id": self.settings.oidc_client_id,
            "code_verifier": code_verifier,
        }
        if self.settings.oidc_client_secret:
            data["client_secret"] = self.settings.oidc_client_secret
        resp = await self._request(
            "POST",
            token_endpoint,
            data=data,
            headers={"Accept": "application/json"},
        )
        if resp.status_code >= 400:
            logger.warning("OIDC token exchange failed status=%s", resp.status_code)
            raise AppError("UNAUTHORIZED", "OIDC token exchange failed", status_code=401)
        body = resp.json()
        if not isinstance(body, dict):
            raise AppError("BAD_GATEWAY", "Invalid OIDC token response", status_code=502)
        return body

    async def email_from_tokens(
        self,
        id_token: str | None,
        access_token: str | None,
        userinfo_endpoint: str | None,
        *,
        jwks_uri: str | None = None,
        audience: str | None = None,
        issuer: str | None = None,
    ) -> str:
        email: str | None = None
        if id_token:
            email = await self._email_from_id_token(
                id_token,
                jwks_uri=jwks_uri,
                audience=audience,
                issuer=issuer,
            )
        if not email and access_token and userinfo_endpoint:
            email = await self._email_from_userinfo(access_token, userinfo_endpoint)
        if not email:
            raise AppError(
                "VALIDATION_ERROR",
                "OIDC response missing email",
                status_code=422,
            )
        return email.strip().lower()

    async def _email_from_id_token(
        self,
        id_token: str,
        *,
        jwks_uri: str | None,
        audience: str | None,
        issuer: str | None,
    ) -> str | None:
        if jwks_uri:
            try:
                claims = await self._verify_id_token(
                    id_token,
                    jwks_uri=jwks_uri,
                    audience=audience,
                    issuer=issuer,
                )
                email = claims.get("email")
                return str(email) if email else None
            except Exception:
                logger.debug("JWKS id_token verify failed; falling back to userinfo", exc_info=True)
                return None
        try:
            claims = jwt.decode(
                id_token,
                options={"verify_signature": False},
                algorithms=["RS256", "HS256", "ES256", "PS256"],
            )
        except jwt.PyJWTError:
            return None
        email = claims.get("email")
        return str(email) if email else None

    async def _verify_id_token(
        self,
        id_token: str,
        *,
        jwks_uri: str,
        audience: str | None,
        issuer: str | None,
    ) -> dict[str, Any]:
        resp = await self._request("GET", jwks_uri)
        resp.raise_for_status()
        jwks = resp.json()
        key_set = jwt.PyJWKSet.from_dict(jwks)
        header = jwt.get_unverified_header(id_token)
        kid = header.get("kid")
        signing_key = None
        if kid:
            for key in key_set.keys:
                if key.key_id == kid:
                    signing_key = key
                    break
        if signing_key is None and key_set.keys:
            signing_key = key_set.keys[0]
        if signing_key is None:
            raise ValueError("JWKS has no keys")
        decode_kwargs: dict[str, Any] = {
            "algorithms": [header.get("alg", "RS256")],
        }
        if audience:
            decode_kwargs["audience"] = audience
        if issuer:
            decode_kwargs["issuer"] = issuer
        return jwt.decode(id_token, signing_key.key, **decode_kwargs)

    async def _email_from_userinfo(self, access_token: str, userinfo_endpoint: str) -> str | None:
        resp = await self._request(
            "GET",
            userinfo_endpoint,
            headers={"Authorization": f"Bearer {access_token}"},
        )
        if resp.status_code >= 400:
            logger.warning("OIDC userinfo failed status=%s", resp.status_code)
            return None
        body = resp.json()
        if not isinstance(body, dict):
            return None
        email = body.get("email")
        return str(email) if email else None

    async def _request(self, method: str, url: str, **kwargs: Any) -> httpx.Response:
        if self._http is not None:
            return await self._http.request(method, url, **kwargs)
        async with httpx.AsyncClient(timeout=HTTP_TIMEOUT) as client:
            return await client.request(method, url, **kwargs)
