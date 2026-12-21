from fastapi import Request,FastAPI,status
from fastapi.responses import JSONResponse
import exceptions.exceptions as exc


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