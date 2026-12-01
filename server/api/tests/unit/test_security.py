"""Unit tests for app.core.security — spec: user-auth / JWT & password."""

from uuid import uuid4

import jwt
import pytest

from app.core.security import (
    create_access_token,
    decode_access_token,
    hash_password,
    verify_password,
)
from app.core.settings import Settings


def test_hash_and_verify_password_roundtrip(settings: Settings) -> None:
    # U-SEC-01
    hashed = hash_password("secret-ok")
    assert hashed != "secret-ok"
    assert verify_password("secret-ok", hashed) is True


def test_verify_password_rejects_wrong_secret() -> None:
    # U-SEC-02
    hashed = hash_password("secret-ok")
    assert verify_password("wrong", hashed) is False


def test_access_token_roundtrip(settings: Settings) -> None:
    # U-SEC-03
    user_id = uuid4()
    token = create_access_token(user_id=user_id, settings=settings)
    assert decode_access_token(token, settings) == user_id


def test_decode_rejects_tampered_token(settings: Settings) -> None:
    # U-SEC-04
    user_id = uuid4()
    token = create_access_token(user_id=user_id, settings=settings)
    bad = token[:-4] + "xxxx"
    with pytest.raises(jwt.PyJWTError):
        decode_access_token(bad, settings)
