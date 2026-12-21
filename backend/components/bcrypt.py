import bcrypt
from backend.components.config import settings


def _encode_password(password: str) -> bytes:
    if not isinstance(password, str):
        raise TypeError("password must be a string")

    password_bytes = password.encode("utf-8")
    if len(password_bytes) > settings.bcrypt_max_password_bytes:
        raise ValueError("password must be at most 72 UTF-8 bytes for bcrypt")

    return password_bytes



def hash_password(password: str) -> str:
    """Hash a plaintext password using bcrypt and return the encoded hash."""
    password_bytes = _encode_password(password)
    return bcrypt.hashpw(password_bytes, bcrypt.gensalt()).decode("ascii")


def verify_password(password: str, hashed_password: str) -> bool:
    """Check a plaintext password against its bcrypt hash."""
    password_bytes = _encode_password(password)
    return bcrypt.checkpw(password_bytes, hashed_password.encode("ascii"))