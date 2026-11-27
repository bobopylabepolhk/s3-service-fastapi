from fastapi import status

from application.constants import S3Folder
from application.exceptions.base import WrappedHTTPException


class InvalidS3FolderException(WrappedHTTPException):
    """An invalid S3 folder is provided."""

    def __init__(self, s3_folder: S3Folder) -> None:
        super().__init__(
            status.HTTP_400_BAD_REQUEST,
            "Invalid folder",
            f"The provided folder [{s3_folder.value}] is invalid.",
        )


class S3UploadException(WrappedHTTPException):
    """An upload to S3 fails."""

    def __init__(self) -> None:
        super().__init__(
            status.HTTP_400_BAD_REQUEST,
            "Upload failed",
            f"Failed to upload the file.",
        )


class S3DownloadException(WrappedHTTPException):
    """A download from S3 fails."""

    def __init__(self) -> None:
        super().__init__(
            status.HTTP_400_BAD_REQUEST,
            "Download failed",
            f"Failed to download the file.",
        )
