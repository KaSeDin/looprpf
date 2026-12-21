from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field,Secret

class UserCreate(BaseModel):
    name: str = Field(min_length=5,max_length=30)
    email: str
    password: str
    role: str | None = None

class UserResponse(BaseModel):
    model_config=ConfigDict(from_attributes=True)

    id: UUID
    name: str
    email: str
    role: str
    created_at: datetime
    updated_at: datetime

class UserDelete(BaseModel):

    email: str
    password: str

class UserCredentials(BaseModel):
    model_config=ConfigDict(from_attributes=True)
    
    id: UUID
    email: str
    password : str
    role: str