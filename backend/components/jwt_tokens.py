from datetime import datetime, timedelta, timezone
from typing import Any, Literal
from uuid import UUID
import jwt

from .config import settings


_JWT_ALGORITHM = "HS256"
_TokenType = Literal["access", "refresh"]


def _get_signing_key() -> str:
    secret_key = settings.jwt_secret_key
    if secret_key is None or not secret_key.get_secret_value():
        raise RuntimeError("JWT_SECRET_KEY must be configured to use JWT tokens")

    value = secret_key.get_secret_value()
    if len(value.encode("utf-8")) < 32:
        raise RuntimeError("JWT_SECRET_KEY must be at least 32 bytes for HS256")

    return value


def _create_token(
    user_id: str | int,
    role: str,
    token_type: _TokenType,
    lifetime: timedelta,
    now: datetime,
    signing_key: str,
) -> str:
    if lifetime <= timedelta(0):
        raise ValueError("token lifetime must be greater than zero")

    payload = {
        "user_id": str(user_id),
        "role": role,
        "token_type": token_type,
        "iat": now,
        "exp": now + lifetime,
    }
    return jwt.encode(payload, signing_key, algorithm=_JWT_ALGORITHM)


def create_tokens(user_id: UUID | int, role: str) -> tuple[str, str]:
    """Create an access token and a refresh token, in that order."""
    if isinstance(user_id, bool) or not isinstance(user_id, (str, UUID)):
        raise TypeError("user_id must be a string or integer")
    if not isinstance(role, str) or not role.strip():
        raise ValueError("role must be a non-empty string")

    now = datetime.now(timezone.utc)
    signing_key = _get_signing_key()
    access_token = _create_token(
        user_id,
        role,
        "access",
        timedelta(minutes=settings.jwt_access_token_expire_minutes),
        now,
        signing_key,
    )
    refresh_token = _create_token(
        user_id,
        role,
        "refresh",
        timedelta(minutes=settings.jwt_refresh_token_expire_minutes),
        now,
        signing_key,
    )
    return access_token, refresh_token

def create_access_token_from_refresh_token(refresh_token: str) -> str:
    claims = jwt.decode(
        refresh_token,
        _get_signing_key(),
        algorithms=[_JWT_ALGORITHM],
        options={"require": ["user_id", "role", "token_type", "exp"]},
    )

    if claims["token_type"] != "refresh":
        raise jwt.InvalidTokenError("Token is not a refresh token")

    now = datetime.now(timezone.utc)
    return _create_token(
        claims["user_id"],
        claims["role"],
        "access",
        timedelta(minutes=settings.jwt_access_token_expire_minutes),
        now,
        _get_signing_key(),
    )

def decode_access_token(token: str) -> dict[str, Any]:
    """Validate a signed JWT and return its claims."""
    claims = jwt.decode(
        token,
        _get_signing_key(),
        algorithms=[_JWT_ALGORITHM],
        options={"require": ["user_id", "role", "token_type", "exp"]},
    )
    if claims["token_type"] != "access":
        raise jwt.InvalidTokenError("Token is not an access token")
    return claims
