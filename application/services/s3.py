import asyncio

import boto3
from botocore.response import StreamingBody
from fastapi import UploadFile

from application.exceptions.s3 import S3DownloadException, S3UploadException
from application.mixins.services import S3ServiceMixin


class S3Service(S3ServiceMixin):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.client = boto3.client("s3", region_name=self.settings.AWS_S3_REGION)

    async def upload(self, file: UploadFile, key: str) -> None:
        """Upload a file to S3.

        Args:
            file: The file to upload.
            key: The key of the object in S3.

        Returns:
            None.

        Raises:
            S3UploadException: If the file fails to upload.
        """
        response = await asyncio.to_thread(
            self.client.put_object,
            Body=file.file,
            Bucket=self.settings.AWS_S3_BUCKET,
            Key=key,
        )

        if not response:
            raise S3UploadException

    async def download(self, key: str) -> StreamingBody:
        """Download a file from S3.

        Args:
            key: The key of the object in S3.

        Returns:
            The file from S3.

        Raises:
            S3DownloadException: If the file fails to download.
        """
        response = await asyncio.to_thread(
            self.client.get_object,
            Bucket=self.settings.AWS_S3_BUCKET,
            Key=key,
        )

        if not response:
            raise S3DownloadException

        return response.get("Body")
