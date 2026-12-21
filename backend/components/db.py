from contextlib import contextmanager
from functools import lru_cache
from typing import Iterator

from pydantic import SecretStr
from sqlalchemy import create_engine
from sqlalchemy.engine import Engine
from sqlalchemy.orm import DeclarativeBase, Session, sessionmaker

from .config import settings


class Base(DeclarativeBase):
    pass


class Database:
    def __init__(self, database_url: str | SecretStr | None = None):
        configured_url = (
            database_url if database_url is not None else settings.database_url
        )
        if isinstance(configured_url, SecretStr):
            configured_url = configured_url.get_secret_value()
        if not configured_url:
            raise RuntimeError(
                "DATABASE_URL must be configured to connect to the database"
            )

        self.engine: Engine = create_engine(configured_url, pool_pre_ping=True)
        self._session_factory = sessionmaker(
            bind=self.engine,
            autoflush=False,
            expire_on_commit=False,
        )

    @contextmanager
    def session(self) -> Iterator[Session]:
        """Yield a session, committing on success and rolling back on errors."""
        session = self._session_factory()
        try:
            with session.begin():
                yield session
        finally:
            session.close()

    def dispose(self) -> None:
        self.engine.dispose()


@lru_cache(maxsize=1)
def get_database() -> Database:
    return Database()


def get_db() -> Iterator[Session]:
    with get_database().session() as session:
        yield session
