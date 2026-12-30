from uuid import UUID

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from jwt.exceptions import InvalidTokenError
from exceptions.exception_handlers import register_exception_handler
import components.models
from components.jwt_tokens import decode_access_token
from components.router import api_router

_PUBLIC_PATHS = {
    "/health",
    "/api/auth/login",
    "/api/auth/signup"
}

_REFRESH_PATH = "/api/auth/refresh"


def _unauthorized_response(detail: str) -> JSONResponse:
    return JSONResponse(
        status_code=401,
        content={"detail": detail},
        headers={"WWW-Authenticate": "Bearer"},
    )


app = FastAPI(title="LoopRPF Backend")

register_exception_handler(app)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)


@app.middleware("http")
async def require_jwt_for_protected_routes(request: Request, call_next):
    path = request.url.path.rstrip("/") or "/"
    if request.method == "OPTIONS" or path in _PUBLIC_PATHS:
        return await call_next(request)

    authorization = request.headers.get("Authorization", "").split()
    if len(authorization) != 2 or authorization[0].lower() != "bearer":
        return _unauthorized_response("Not authenticated")

    if path == _REFRESH_PATH:
        return await call_next(request)

    try:
        claims = decode_access_token(authorization[1])
    except InvalidTokenError:
        return _unauthorized_response("Invalid or expired token")

    user_id = claims.get("user_id")
    role = claims.get("role")
    if not isinstance(user_id, str) or not isinstance(role, str) or not role.strip():
        return _unauthorized_response("Invalid or expired token")

    try:
        request.state.user_id = UUID(user_id)
        request.state.role = role
    except ValueError:
        return _unauthorized_response("Invalid or expired token")

    return await call_next(request)


@app.get("/health")
def health_check():
    return {"status":"ok"}


@app.get("/protected")
def protected_endpoint(request: Request):
    return {
        "user_id": request.state.user_id,
        "role": request.state.role,
    }


app.include_router(api_router)