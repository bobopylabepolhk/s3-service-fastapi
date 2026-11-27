from fastapi import status

from application.exceptions.base import WrappedHTTPException


class OneTimeAccessTokenExpiredException(WrappedHTTPException):
    """One-time access token has expired."""

    def __init__(self) -> None:
        super().__init__(
            status.HTTP_400_BAD_REQUEST,
            "Access expired",
            "The one-time access token granting access to this file has expired.",
        )
