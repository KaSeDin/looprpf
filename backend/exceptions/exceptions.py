class AppError(Exception):

    def __init__(self,message:str) -> None:
        self.message=message
        super().__init__(message)

class DuplicateRoleError(AppError):
    pass

class RoleNotFound(AppError):
    pass
