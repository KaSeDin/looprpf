from pydantic import BaseModel, ConfigDict, Field,Secret


class AuthLogin(BaseModel):
    email:str
    password:str

class TokenResponse(BaseModel):
    accesstoken:str
    refreshtoken:str
