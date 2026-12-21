from auth import dto
import users.services as user_service 
from components.jwt_tokens import create_tokens
from sqlalchemy.orm import Session
from components.bcrypt import verify_password
import exceptions.exceptions as exc

def get_tokens_from_login(data:dto.AuthLogin,db:Session) -> dto.TokenResponse:
    user = user_service.get_user_credentials(data.email,db)
    if not verify_password(data.password, user.password):
        raise exc.UnauthorizedUserError("Incorrect user credentials")
    tokens=create_tokens(user.id,user.role)
    return dto.TokenResponse(accesstoken=tokens[0],refreshtoken=tokens[1])
