from fastapi import Depends,APIRouter,Request
from components.db import get_db
from typing import Annotated
from sqlalchemy.orm import Session
from users import dto,services

router=APIRouter(prefix="/users")
dbsession=Annotated[Session,Depends(get_db)]


@router.get("/",response_model=dto.UserResponse)
def get_user(request:Request,db:dbsession):
    user_id = getattr(request.state, "user_id", None)
    return services.get_user_by_id(user_id,db)

@router.post("/",response_model=dto.UserResponse)
def create_user(data:dto.UserCreate,db:dbsession):
    return services.create_user(data,db)

@router.delete("/")
def delete_user(request:Request,data:dto.UserDelete,db:dbsession):
    user_id = getattr(request.state, "user_id", None)
    return services.delete_user_by_email(user_id,data,db)
