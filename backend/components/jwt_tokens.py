from datetime import datetime, timedelta, timezone
from typing import Any

import jwt

from .config import settings


_JWT_ALGORITHM = "HS256"


def _get_signing_key() -> str:
    secret_key = settings.jwt_secret_key
    if secret_key is None or not secret_key.get_secret_value():
        raise RuntimeError("JWT_SECRET_KEY must be configured to use JWT tokens")

    value = secret_key.get_secret_value()
    if len(value.encode("utf-8")) < 32:
        raise RuntimeError("JWT_SECRET_KEY must be at least 32 bytes for HS256")

    return value


def create_access_token(
    user_id: str | int,
    role: str,
    expires_delta: timedelta | None = None,
) -> str:
    """Create a signed JWT containing the user ID and role."""
    if isinstance(user_id, bool) or not isinstance(user_id, (str, int)):
        raise TypeError("user_id must be a string or integer")
    if not isinstance(role, str) or not role.strip():
        raise ValueError("role must be a non-empty string")

    now = datetime.now(timezone.utc)
    lifetime = (
        expires_delta
        if expires_delta is not None
        else timedelta(minutes=settings.jwt_access_token_expire_minutes)
    )
    if lifetime <= timedelta(0):
        raise ValueError("token lifetime must be greater than zero")

    payload = {
        "user_id": str(user_id),
        "role": role,
        "iat": now,
        "exp": now + lifetime,
    }
    return jwt.encode(payload, _get_signing_key(), algorithm=_JWT_ALGORITHM)


def decode_access_token(token: str) -> dict[str, Any]:
    """Validate a signed JWT and return its claims."""
    return jwt.decode(
        token,
        _get_signing_key(),
        algorithms=[_JWT_ALGORITHM],
        options={"require": ["user_id", "role", "exp"]},
    )
