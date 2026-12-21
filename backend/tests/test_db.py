import pytest
from pydantic import SecretStr
from sqlalchemy import Column, Integer, MetaData, Table, func, insert, select

from components import config
from components.db import Database


_metadata = MetaData()
_records = Table(
    "transaction_records",
    _metadata,
    Column("id", Integer, primary_key=True),
)


@pytest.fixture
def database():
    database = Database("sqlite+pysqlite:///:memory:")
    _metadata.create_all(database.engine)
    yield database
    database.dispose()


def test_session_commits_on_success(database):
    with database.session() as session:
        session.execute(insert(_records).values(id=1))

    with database.session() as session:
        count = session.scalar(select(func.count()).select_from(_records))

    assert count == 1


def test_session_rolls_back_on_exception(database):
    with pytest.raises(RuntimeError, match="abort transaction"):
        with database.session() as session:
            session.execute(insert(_records).values(id=1))
            raise RuntimeError("abort transaction")

    with database.session() as session:
        count = session.scalar(select(func.count()).select_from(_records))

    assert count == 0


def test_database_requires_a_url_when_not_provided(monkeypatch):
    monkeypatch.setattr(config.settings, "database_url", None)

    with pytest.raises(RuntimeError, match="DATABASE_URL"):
        Database()


def test_database_uses_configured_url(monkeypatch):
    monkeypatch.setattr(
        config.settings,
        "database_url",
        SecretStr("sqlite+pysqlite:///:memory:"),
    )

    database = Database()

    assert database.engine.url.drivername == "sqlite+pysqlite"
    database.dispose()
