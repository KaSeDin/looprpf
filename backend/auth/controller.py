from fastapi import Depends,APIRouter
from components.db import get_db
from typing import Annotated
from sqlalchemy.orm import Session
from auth import dto,services

router=APIRouter(prefix="/auth")
dbsession=Annotated[Session,Depends(get_db)]


@router.get("/login",response_model=dto.TokenResponse)
def get_user(data:dto.AuthLogin,db:dbsession):
    return services.get_tokens_from_login(data,db)
