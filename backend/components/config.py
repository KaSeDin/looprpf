from pathlib import Path

from pydantic import Field, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


_ENV_FILE = Path(__file__).resolve().parents[1] / ".env"


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=_ENV_FILE,
        env_file_encoding="utf-8",
        extra="ignore",
    )
    bcrypt_max_password_bytes: int = Field(default=72, gt=0, le=72)
    database_url: SecretStr | None = None
    jwt_secret_key: SecretStr | None = None
    jwt_access_token_expire_minutes: int = Field(default=30, gt=0)
    jwt_refresh_token_expire_minutes: int = Field(default=60, gt=0)
    seed_admin_email: str | None = None
    seed_admin_password: SecretStr | None = None
    test_database_url: SecretStr | None = None
    test_jwt_secret_key: SecretStr | None = None

settings = Settings()
