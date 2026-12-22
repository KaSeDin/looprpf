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
    authorization = request.headers.get("Authorization", "").split()
    if len(authorization) != 2 or authorization[0].lower() != "bearer":
        raise exc.UnauthorizedUserError("Refresh token is required")

    return services.get_access_token_from_refresh_token(authorization[1])
