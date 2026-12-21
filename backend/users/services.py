from uuid import UUID
from sqlalchemy import select
from sqlalchemy.orm import Session
import exceptions.exceptions as exc
from components.bcrypt import hash_password, verify_password
from roles import services as role_services
from users import dto
from users.user import User


def get_user_by_id(user_id: UUID, db: Session) -> dto.UserResponse:
    user = db.get(User, user_id)
    if user is None or not user.is_active:
        raise exc.UserNotFound("User not found")

    role = role_services.get_role_by_id(user.role_id, db)
    return dto.UserResponse(
        id=user.id,
        name=user.name,
        email=user.email,
        role=role.name,
        created_at=user.created_at,
        updated_at=user.updated_at,
    )

def create_user(data:dto.UserCreate,db:Session) -> dto.UserResponse:
    existing_user = db.scalar(select(User).where(User.email == data.email))
    if existing_user is not None:
        raise exc.DuplicateUserError("The given email already exists")

    role_name = (data.role if data.role is not None else "USER").upper()
    role_id = role_services.get_role_by_name(role_name, db)
    user = User(
        name=data.name,
        email=data.email,
        password_hash=hash_password(data.password),
        role_id=role_id,
    )
    db.add(user)
    db.flush()
    db.refresh(user)
    return get_user_by_id(user.id, db)

def delete_user_by_email(user_id:str,data:dto.UserDelete,db:Session) -> None:
    user = db.get(User, user_id)
    if user.email!=data.email or user is None or not user.is_active or not verify_password(data.password, user.password_hash):
        raise exc.UserNotFound("User not found")

    user.is_active = False
    db.flush()

def delete_user_by_id(user_id: UUID, db: Session) -> None:
    user = db.get(User, user_id)
    if user is None or not user.is_active:
        raise exc.UserNotFound("Role not found")

    user.is_active = False
    db.flush()


def get_user_by_email(email: str, db: Session) -> dto.UserResponse:
    user = db.scalar(
        select(User).where(
            User.email==email,
            User.is_active.is_(True),
        )
    )
    
    if user is None or not user.is_active:
        raise exc.UserNotFound("User not found")

    role = role_services.get_role_by_id(user.role_id, db)
    return dto.UserResponse(
        id=user.id,
        name=user.name,
        email=user.email,
        role=role.name,
        created_at=user.created_at,
        updated_at=user.updated_at,
    )


def get_user_credentials(email:str,db:Session) -> dto.UserCredentials:
    user = db.scalar(
        select(User).where(
            User.email==email,
            User.is_active.is_(True),
        )
    )
    
    if user is None or not user.is_active:
        raise exc.UserNotFound("User not found")

    role = role_services.get_role_by_id(user.role_id, db)

    return dto.UserCredentials(
        id=user.id,
        password=user.password_hash,
        email=user.email,
        role=role.name
    )
