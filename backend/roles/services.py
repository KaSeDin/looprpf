from uuid import UUID

from fastapi import HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session
import exceptions.exceptions as exc
from roles import dto
from roles.role import Role


def create_role(data: dto.RoleCreate, db: Session) -> dto.RoleResponse:
    existing_role = db.scalar(select(Role).where(Role.name == data.name))
    if existing_role is not None:
        raise exc.DuplicateRoleError("The given role already exists")

    role = Role(name=data.name, created_by=data.created_by)
    db.add(role)
    db.flush()
    db.refresh(role)
    return dto.RoleResponse.model_validate(role)


def get_role(role_id: UUID, db: Session) -> dto.RoleResponse:
    role = db.get(Role, role_id)
    if role is None or not role.is_active:
        raise exc.RoleNotFound("Role not found")

    return dto.RoleResponse.model_validate(role)


def delete_role(role_id: UUID, db: Session) -> None:
    role = db.get(Role, role_id)
    if role is None or not role.is_active:
        raise exc.RoleNotFound("Role not found")

    role.is_active = False
    db.flush()
