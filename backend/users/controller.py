from fastapi import Depends,APIRouter
from components.db import get_db
from typing import Annotated
from sqlalchemy.orm import Session


router=APIRouter(prefix="/users")
dbsession=Annotated[Session,Depends(get_db)]


@router.get("/{user_id}")
def get_user(user_id:str,db:dbsession):
    return {"message": f"Hello {user_id}"}

@router.post("")
def create_user(db:dbsession):
    return {"message":"Hello World"}

@router.delete("/{user_id}")
def delete_user(user_id:str,db:dbsession):
    return {"message": f"User deleted: {user_id}"}
