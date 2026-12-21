from fastapi import Request,FastAPI,status
from fastapi.responses import JSONResponse
import exceptions.exceptions as exc
from fastapi.exceptions import RequestValidationError

def register_exception_handler(app:FastAPI) -> None:

    @app.exception_handler(exc.DuplicateRoleError)
    async def handle_not_found(request:Request,exc:exc.DuplicateRoleError) -> JSONResponse:
        return JSONResponse(
            status_code=status.HTTP_409_CONFLICT,
            content={"error": "role_elready_exist", "detail": exc.message},
        )

    @app.exception_handler(exc.RoleNotFound)
    async def handle_not_found(request:Request,exc:exc.RoleNotFound) -> JSONResponse:
        return JSONResponse(
            status_code=status.HTTP_404_NOT_FOUND,
            content={"error": "role_does_not_exist", "detail": exc.message},
        )

    @app.exception_handler(exc.UserNotFound)
    async def handle_not_found(request:Request,exc:exc.UserNotFound) -> JSONResponse:
        return JSONResponse(
            status_code=status.HTTP_404_NOT_FOUND,
            content={"error": "user_does_not_exist", "detail": exc.message},
        )

    @app.exception_handler(exc.DuplicateUserError)
    async def handle_not_found(request:Request,exc:exc.DuplicateUserError) -> JSONResponse:
        return JSONResponse(
            status_code=status.HTTP_409_CONFLICT,
            content={"error": "user_already_exist", "detail": exc.message},
        )

    @app.exception_handler(exc.ValueError)
    async def handle_not_found(request:Request,exc:exc.ValueError) -> JSONResponse:
        return JSONResponse(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            content={"error": "unprocessable_content", "detail": exc.message},
        )

    @app.exception_handler(RequestValidationError)
    async def handle_not_found(request:Request,exc:RequestValidationError) -> JSONResponse:
        return JSONResponse(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            content={"error": "unprocessable_content", "detail": exc.errors()[0]["msg"]},
        )

    @app.exception_handler(exc.UnauthorizedUserError)
    async def handle_not_found(request:Request,exc:exc.UnauthorizedUserError) -> JSONResponse:
        return JSONResponse(
            status_code=status.HTTP_401_UNAUTHORIZED,
            content={"error": "unauthroized_user", "detail": exc.message},
        )