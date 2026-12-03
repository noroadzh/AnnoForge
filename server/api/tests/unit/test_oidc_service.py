from unittest.mock import AsyncMock, MagicMock

import jwt
import pytest

from app.core.errors import AppError
from app.core.settings import Settings
from app.services.oidc_service import OidcService


def _settings(**kwargs: str) -> Settings:
    base = {
        "jwt_secret": "unit-test-secret-key-32bytes-min!",
        "oidc_issuer": "https://idp.example",
        "oidc_client_id": "cid",
        "oidc_client_secret": "csecret",
        "oidc_redirect_uri": "http://127.0.0.1:8000/api/v1/auth/oidc/callback",
    }
    base.update(kwargs)
    return Settings(**base)


def test_pkce_and_signed_state_roundtrip() -> None:
    svc = OidcService(_settings())
    verifier, challenge = svc.make_pkce_pair()
    assert len(verifier) > 20
    assert len(challenge) > 20
    state = svc.pack_state(verifier)
    assert svc.parse_state(state) == verifier


def test_parse_state_rejects_tamper() -> None:
    svc = OidcService(_settings())
    state = svc.pack_state("abc")
    with pytest.raises(AppError) as ei:
        svc.parse_state(state + "x")
    assert ei.value.status_code == 422


def test_require_configured_unconfigured() -> None:
    svc = OidcService(Settings(oidc_issuer="", oidc_client_id=""))
    assert svc.configured() is False
    with pytest.raises(AppError) as ei:
        svc.require_configured()
    assert ei.value.status_code == 501


def test_require_configured_missing_client_id() -> None:
    svc = OidcService(Settings(oidc_issuer="https://idp.example", oidc_client_id=""))
    with pytest.raises(AppError) as ei:
        svc.require_configured()
    assert ei.value.status_code == 501


@pytest.mark.asyncio
async def test_authorization_redirect_url_unconfigured() -> None:
    svc = OidcService(Settings(oidc_issuer="", oidc_client_id=""))
    with pytest.raises(AppError) as ei:
        await svc.authorization_redirect_url()
    assert ei.value.status_code == 501


@pytest.mark.asyncio
async def test_exchange_code_and_email_happy_path() -> None:
    settings = _settings()
    id_token = jwt.encode(
        {"email": "a@example.com", "sub": "1"},
        "unit-test-secret-key-32bytes-min!",
        algorithm="HS256",
    )
    discovery = {
        "issuer": "https://idp.example",
        "authorization_endpoint": "https://idp.example/auth",
        "token_endpoint": "https://idp.example/token",
        "userinfo_endpoint": "https://idp.example/userinfo",
    }

    token_resp = MagicMock()
    token_resp.status_code = 200
    token_resp.json.return_value = {
        "id_token": id_token,
        "access_token": "access-tok",
    }

    client = MagicMock()
    client.request = AsyncMock(return_value=token_resp)
    svc = OidcService(settings, http_client=client)

    tokens = await svc.exchange_code(
        code="auth-code",
        code_verifier="verifier-xyz",
        discovery=discovery,
    )
    assert tokens["access_token"] == "access-tok"

    email = await svc.email_from_tokens(
        tokens.get("id_token"),
        tokens.get("access_token"),
        discovery.get("userinfo_endpoint"),
        jwks_uri=None,
    )
    assert email == "a@example.com"

    post = client.request.await_args_list[0]
    assert post.args[0] == "POST"
    assert post.args[1] == "https://idp.example/token"
    assert post.kwargs["data"]["code"] == "auth-code"
    assert post.kwargs["data"]["code_verifier"] == "verifier-xyz"
    assert post.kwargs["data"]["client_secret"] == "csecret"


@pytest.mark.asyncio
async def test_email_from_userinfo_when_jwks_fails() -> None:
    client = MagicMock()
    jwks_resp = MagicMock()
    jwks_resp.status_code = 200
    jwks_resp.raise_for_status = MagicMock()
    jwks_resp.json.return_value = {"keys": []}

    userinfo_resp = MagicMock()
    userinfo_resp.status_code = 200
    userinfo_resp.json.return_value = {"email": "User@Example.COM"}

    client.request = AsyncMock(side_effect=[jwks_resp, userinfo_resp])
    svc = OidcService(_settings(), http_client=client)
    # Fake id_token; JWKS empty → verify fails → userinfo
    id_token = jwt.encode(
        {"email": "ignored@example.com", "sub": "1"},
        "unit-test-secret-key-32bytes-min!",
        algorithm="HS256",
    )
    email = await svc.email_from_tokens(
        id_token,
        "tok",
        "https://idp.example/userinfo",
        jwks_uri="https://idp.example/jwks",
    )
    assert email == "user@example.com"


@pytest.mark.asyncio
async def test_email_from_userinfo_when_no_id_token() -> None:
    client = MagicMock()
    resp = MagicMock()
    resp.status_code = 200
    resp.json.return_value = {"email": "User@Example.COM"}
    client.request = AsyncMock(return_value=resp)
    svc = OidcService(_settings(), http_client=client)
    email = await svc.email_from_tokens(
        None,
        "tok",
        "https://idp.example/userinfo",
    )
    assert email == "user@example.com"


@pytest.mark.asyncio
async def test_missing_email_raises() -> None:
    svc = OidcService(_settings(), http_client=MagicMock())
    with pytest.raises(AppError) as ei:
        await svc.email_from_tokens(None, None, None)
    assert ei.value.status_code == 422
