from fastapi import APIRouter

from users import controller as users
from auth import controller as auth
from roles import controller as roles

api_router = APIRouter(prefix="/api")

api_router.include_router(users.router)
api_router.include_router(roles.router)
api_router.include_router(auth.router)
