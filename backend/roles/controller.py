from typing import Annotated
from uuid import UUID

from fastapi import APIRouter, Depends, Response, status
from sqlalchemy.orm import Session

from components.db import get_db
from roles import dto, services


router = APIRouter(prefix="/roles")
dbsession = Annotated[Session, Depends(get_db)]


@router.get("/{role_id}", response_model=dto.RoleResponse)
def get_role(role_id: UUID, db: dbsession):
    return services.get_role_by_id(role_id, db)


@router.post("/", response_model=dto.RoleResponse, status_code=status.HTTP_201_CREATED)
def create_role(data: dto.RoleCreate, db: dbsession):
    return services.create_role(data, db)


@router.delete("/{role_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_role(role_id: UUID, db: dbsession) -> Response:
    services.delete_role_by_id(role_id, db)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
