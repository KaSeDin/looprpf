from fastapi import Depends,APIRouter
from components.db import get_db
from typing import Annotated
from sqlalchemy.orm import Session
from users import dto,services

router=APIRouter(prefix="/users")
dbsession=Annotated[Session,Depends(get_db)]


@router.get("/{user_id}",response_model=dto.UserResponse)
def get_user(user_id:str,db:dbsession):
    return services.get_user_by_id(user_id,db)

@router.post("",response_model=dto.UserResponse)
def create_user(data:dto.UserCreate,db:dbsession):
    return services.create_user(data,db)

@router.delete("/{user_id}")
def delete_user(user_id:str,data:dto.UserDelete,db:dbsession):
    return services.delete_user_by_email(user_id,data,db)
