from fastapi import status

from application.exceptions.base import WrappedHTTPException


class FileTooLargeException(WrappedHTTPException):
    """File size exceeds the maximum allowed size."""

    def __init__(self, max_bytes: int) -> None:
        """Calculate the maximum file size in MB and initialize the exception.

        Args:
            max_bytes: the maximum file size in bytes.

        Returns:
            None
        """
        size_in_mb = max_bytes / 1024 / 1024
        super().__init__(
            status.HTTP_400_BAD_REQUEST,
            "File size exceeded",
            f"The maximum file size is {size_in_mb} MB",
        )
