"""remove user name length constraint

Revision ID: c3c41bd30b90
Revises: 7d829dcdb48b
Create Date: 2026-12-21 17:16:03.396295

"""
from datetime import datetime, timezone
from typing import Sequence, Union
from uuid import UUID

from alembic import op
import sqlalchemy as sa

from components.bcrypt import hash_password
from components.config import settings


# revision identifiers, used by Alembic.
revision: str = 'c3c41bd30b90'
down_revision: Union[str, Sequence[str], None] = '7d829dcdb48b'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


ADMIN_ROLE_ID = UUID("5fd1e613-9ce3-4f69-84b4-75e2ed7b49e1")
ADMIN_USER_ID = UUID("c80c368c-949a-4a2d-b3ec-cf528d8f78fb")


def upgrade() -> None:
    op.drop_constraint("ck_users_name_length", "users", type_="check")

    email = settings.seed_admin_email
    password = settings.seed_admin_password
    if not email or password is None or not password.get_secret_value():
        raise RuntimeError(
            "SEED_ADMIN_EMAIL and SEED_ADMIN_PASSWORD must be configured "
            "when applying this migration"
        )

    roles = sa.table(
        "roles",
        sa.column("id", sa.Uuid(as_uuid=True)),
        sa.column("name", sa.String()),
        sa.column("created_by", sa.Uuid(as_uuid=True)),
        sa.column("updated_at", sa.DateTime(timezone=True)),
        sa.column("is_active", sa.Boolean()),
    )
    users = sa.table(
        "users",
        sa.column("id", sa.Uuid(as_uuid=True)),
        sa.column("name", sa.String()),
        sa.column("email", sa.String()),
        sa.column("password", sa.String()),
        sa.column("role_id", sa.Uuid(as_uuid=True)),
        sa.column("updated_at", sa.DateTime(timezone=True)),
        sa.column("is_active", sa.Boolean()),
    )
    connection = op.get_bind()

    existing_role = connection.execute(
        sa.select(roles.c.id, roles.c.is_active).where(roles.c.name == "ADMIN")
    ).one_or_none()
    if existing_role is None:
        admin_role_id = ADMIN_ROLE_ID
        op.bulk_insert(
            roles,
            [
                {
                    "id": admin_role_id,
                    "name": "ADMIN",
                    "created_by": None,
                    "updated_at": datetime.now(timezone.utc),
                    "is_active": True,
                }
            ],
        )
    else:
        if not existing_role.is_active:
            raise RuntimeError("The ADMIN role exists but is inactive")
        admin_role_id = existing_role.id

    existing_user = connection.execute(
        sa.select(users.c.id, users.c.role_id).where(users.c.email == email)
    ).one_or_none()
    if existing_user is None:
        op.bulk_insert(
            users,
            [
                {
                    "id": ADMIN_USER_ID,
                    "name": "Administrator",
                    "email": email,
                    "password": hash_password(password.get_secret_value()),
                    "role_id": admin_role_id,
                    "updated_at": datetime.now(timezone.utc),
                    "is_active": True,
                }
            ],
        )
    elif existing_user.role_id != admin_role_id:
        raise RuntimeError(
            "The seed admin email is already assigned to another role"
        )


def downgrade() -> None:
    roles = sa.table(
        "roles",
        sa.column("id", sa.Uuid(as_uuid=True)),
    )
    users = sa.table(
        "users",
        sa.column("id", sa.Uuid(as_uuid=True)),
    )
    op.execute(users.delete().where(users.c.id == ADMIN_USER_ID))
    op.execute(roles.delete().where(roles.c.id == ADMIN_ROLE_ID))
    op.create_check_constraint(
        "ck_users_name_length",
        "users",
        "length(name) BETWEEN 6 AND 30",
    )
