from pydantic import BaseModel, ConfigDict, Field,Secret


class AuthLogin(BaseModel):
    email:str
    password:str

class TokenResponse(BaseModel):
    accesstoken:str
    refreshtoken:str

class AuthSignup(BaseModel):
    name: str = Field(min_length=5,max_length=30)
    email: str
    password: str
    role: str = Field(default="ADMIN")

