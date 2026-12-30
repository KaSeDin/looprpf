from auth import dto
import users.services as user_service 
from components.jwt_tokens import create_tokens, refresh_access_token
from sqlalchemy.orm import Session
from components.bcrypt import verify_password
import exceptions.exceptions as exc
from jwt.exceptions import InvalidTokenError

def get_tokens_from_login(data:dto.AuthLogin,db:Session) -> dto.TokenResponse:
    user = user_service.get_user_credentials(data.email,db)
    if not verify_password(data.password, user.password):
        raise exc.UnauthorizedUserError("Incorrect user credentials")
    tokens=create_tokens(user.id,user.role)
    return dto.TokenResponse(accesstoken=tokens[0],refreshtoken=tokens[1])


def get_access_token_from_refresh_token(refresh_token: str) -> dto.TokenResponse:
    try:
        access_token = refresh_access_token(refresh_token)
    except InvalidTokenError as error:
        raise exc.UnauthorizedUserError(
            "Invalid or expired refresh token"
        ) from error

    return dto.TokenResponse(
        accesstoken=access_token,
        refreshtoken=refresh_token,
    )


def signup_and_get_tokens(data:dto.AuthSignup,db:Session) -> dto.TokenResponse:
    user= user_service.create_user(data,db)
    tokens=create_tokens(user.id,user.role)
    return dto.TokenResponse(accesstoken=tokens[0],refreshtoken=tokens[1])
    