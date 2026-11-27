from fastapi import status

from application.exceptions.base import WrappedHTTPException


class AuthenticationFailedException(WrappedHTTPException):
    """A user tried to authenticate, but their credentials were incorrect."""

    def __init__(self, message: str = "Your authentication information is incorrect.") -> None:
        super().__init__(
            status.HTTP_401_UNAUTHORIZED,
            "Authentication failed",
            message,
        )


class AuthenticationRequiredException(WrappedHTTPException):
    """A user tried to access a protected resource without authenticating."""

    def __init__(self) -> None:
        super().__init__(
            status.HTTP_401_UNAUTHORIZED,
            "Forbidden",
            "Authentication is required to access this resource.",
        )
