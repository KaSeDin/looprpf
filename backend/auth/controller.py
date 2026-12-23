from fastapi import Depends,APIRouter,Request
from components.db import get_db
from typing import Annotated
from sqlalchemy.orm import Session
from auth import dto,services
import users
import exceptions.exceptions as exc

router=APIRouter(prefix="/auth")
dbsession=Annotated[Session,Depends(get_db)]


@router.post("/login",response_model=dto.TokenResponse)
def get_user(data:dto.AuthLogin,db:dbsession):
    return services.get_tokens_from_login(data,db)

@router.get("/me",response_model=users.dto.UserResponse)
def get_user(request:Request,db:dbsession):
    user_id = getattr(request.state, "user_id", None)
    return users.services.get_user_by_id(user_id,db)

@router.get("/refresh",response_model=dto.TokenResponse)
def refresh_tokens(request: Request):
    refresh_token = request.headers.get("Authorization", "").split()[1]
    return services.get_access_token_from_refresh_token(refresh_token)

@router.post("/signup",response_model=dto.TokenResponse)
def signup_user(data:dto.AuthSignup,db:dbsession):
    return services.signup_and_get_tokens(data,db)
