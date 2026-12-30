from fastapi import Depends,APIRouter,Request
from components.db import get_db
from typing import Annotated
from sqlalchemy.orm import Session

router=APIRouter(prefix="/rfps")
dbsession=Annotated[Session,Depends(get_db)]


@router.get("/")
def get_rfps(db:dbsession):
    return {"mesg":"msg"}