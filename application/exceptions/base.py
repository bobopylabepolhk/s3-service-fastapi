from fastapi import HTTPException, status
from starlette.responses import JSONResponse


class WrappedHTTPException(HTTPException):
    """Consistent error responses with title and message."""

    def __init__(self, http_status: int, title: str, message: str) -> None:
        super().__init__(status_code=http_status, detail={"title": title, "message": message})

    def as_json_response(self) -> JSONResponse:
        """Return the exception as a starlette JSONResponse.

        Returns:
            the exception as a starlette JSONResponse
        """
        return JSONResponse(status_code=self.status_code, content={"detail": self.detail})

    def __str__(self):
        return self.detail["message"]


class NotFoundException(WrappedHTTPException):
    """Entity not found in the database."""

    def __init__(self, entity_name: str, pk: int | str, key_name: str = "ID") -> None:
        """Format the entity name and primary key and initialize the exception.

        Args:
            entity_name: the name of the entity with '.' as a separator.
            pk: the primary key of the entity.

        Returns:
            None
        """
        formatted_name = entity_name.lower().capitalize().replace(".", " ")
        super().__init__(
            status.HTTP_404_NOT_FOUND,
            f"{formatted_name} not found",
            f"{formatted_name} with ${key_name} [{pk}] not found.",
        )


class ForbiddenException(WrappedHTTPException):
    """Insufficient permissions to access the resource or perform action."""

    def __init__(self) -> None:
        super().__init__(
            status.HTTP_403_FORBIDDEN,
            "Forbidden",
            "Insufficient permissions.",
        )
