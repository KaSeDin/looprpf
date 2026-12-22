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
    "/api/auth/refresh"
}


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
    if request.method == "OPTIONS" or request.url.path.rstrip("/") in _PUBLIC_PATHS:
        return await call_next(request)

    authorization = request.headers.get("Authorization", "").split()
    if len(authorization)!=2 or authorization[0].lower() != "bearer":
        return _unauthorized_response("Not authenticated")

    try:
        claims = decode_access_token(authorization[1])
    except InvalidTokenError:
        return _unauthorized_response("Invalid or expired token")

    try:
        request.state.user_id = UUID(claims["user_id"])
    except (TypeError, ValueError):
        return _unauthorized_response("Invalid or expired token")

    request.state.role = claims["role"]
    response = await call_next(request)
    return response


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