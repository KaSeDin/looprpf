from fastapi import APIRouter, FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from jwt.exceptions import InvalidTokenError
from exceptions.exception_handlers import register_exception_handler
import components.models
from components.jwt_tokens import decode_access_token,refresh_access_token
from users import controller as users
from roles import controller as roles
from auth import controller as auth

_PUBLIC_PATHS = {
    "/health",
    "/api/auth/login",
    # "/api/users",
    # "/api/roles"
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
    if len(authorization) not in (2, 3) or authorization[0].lower() != "bearer":
        return _unauthorized_response("Not authenticated")

    refreshed_access_token = None

    try:
        claims = decode_access_token(authorization[1])
    except InvalidTokenError:
        if len(authorization) != 3:
            return _unauthorized_response("Invalid or expired token")

        try:
            refreshed_access_token = refresh_access_token(authorization[2])
            claims = decode_access_token(refreshed_access_token)
        except InvalidTokenError:
            return _unauthorized_response("Invalid or expired token")

    request.state.user_id = claims["user_id"]
    
    request.state.role = claims["role"]
    response = await call_next(request)
    if refreshed_access_token is not None:
        response.headers["X-Access-Token"] = refreshed_access_token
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


api_router = APIRouter(prefix="/api")
api_router.include_router(users.router)
api_router.include_router(roles.router)
api_router.include_router(auth.router)
app.include_router(api_router)