class AppError(Exception):

    def __init__(self,message:str) -> None:
        self.message=message
        super().__init__(message)

class DuplicateRoleError(AppError):
    pass

class RoleNotFound(AppError):
    pass

class UserNotFound(AppError):
    pass

class DuplicateUserError(AppError):
    pass

class ValueError(AppError):
    pass

class UnauthorizedUserError(AppError):
    pass