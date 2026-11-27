import os
import re
import uuid
from datetime import datetime

from botocore.response import StreamingBody
from fastapi import UploadFile
from fastapi.responses import StreamingResponse

from application.api.dependencies.restriction import S3FolderRestriction
from application.constants import S3Folder
from application.exceptions.base import ForbiddenException
from application.exceptions.one_time_access_token import OneTimeAccessTokenExpiredException
from application.gateways.bau import UserMe
from application.mixins.repositories import OneTimeAccessTokenRepositoryMixin, UserActionRepositoryMixin
from application.mixins.services import FileAccessServiceMixin, FileServiceMixin, PDFServiceMixin, S3ServiceMixin
from application.models import OneTimeAccessToken
from application.models.file import File
from application.models.user_action import UserAction
from application.repositories.file import FileRepository
from application.schemas.file import FileUpdateSchema


class FileService(
    FileServiceMixin,
    FileAccessServiceMixin,
    S3ServiceMixin,
    UserActionRepositoryMixin,
    OneTimeAccessTokenRepositoryMixin,
    PDFServiceMixin,
):
    @property
    def repository(self) -> FileRepository:
        return self.file_repository

    @staticmethod
    def _prepare_file_instance(
        file: UploadFile,
        restriction: S3FolderRestriction,
        s3_folder: S3Folder,
        alias: str | None,
        current_user: UserMe | None,
    ) -> File:
        """Process the uploaded file.

        Args:
            file: The uploaded file.
            restriction: The restriction of the folder.
            s3_folder: The folder to upload the file to.
            alias: The alias of the file.
            current_user: The current user.

        Returns:
            The processed file.
        """
        filename, ext = os.path.splitext(file.filename)
        ext = ext.lstrip(".")
        key = f"{s3_folder.value}/{uuid.uuid4().hex}.{ext}"
        return File(
            is_public=restriction.is_public,
            company_id=current_user.company_id if restriction.use_company_id else None,
            s3_key=key,
            filename=filename,
            ext=ext,
            media_type=file.content_type,
            size_bytes=file.size,
            alias=alias,
        )

    def as_streaming_response(
        self, file: StreamingBody, media_type: str, alias: str | None, is_attachment: bool = True
    ) -> StreamingResponse:
        """Convert the file to a streaming response.

        Args:
            file: The file to convert.
            media_type: The media type of the file.
            alias: The alias of the file.
            is_attachment: Whether the file is an attachment.

        Returns:
            The streaming response.
        """
        headers = {
            "Content-Type": media_type,
            "Cache-Control": f"max-age={self.settings.CACHE_CONTROL_MAX_AGE}",
        }
        if alias and is_attachment:
            # Remove non latin-1 characters because they are not allowed in the HTTP headers.
            alias = re.sub(r"[^\x00-\x7F\x80-\xFF\u0100-\u017F\u0180-\u024F\u1E00-\u1EFF]", "", alias)
            headers["Content-Disposition"] = f'attachment; filename="{alias}"'

        return StreamingResponse(
            content=file.iter_chunks(),
            headers=headers,
        )

    async def download_public_file(self, uuid_: str, pages: list[int] | None = None) -> StreamingResponse:
        """Download a public file.

        Args:
            uuid_: The UUID of the file.
            pages: The pages to download.

        Returns:
            The file from S3 or its sub document.
        """
        file_instance = await self.file_access_service.access_public_file(uuid_)
        body = await self.s3_service.download(file_instance.s3_key)
        body = await self.pdf_service.try_sub_document(body, file_instance.ext, pages)
        return self.as_streaming_response(body, media_type=file_instance.media_type, alias=file_instance.alias)

    async def download_private_file(
        self, uuid_: str, current_user: UserMe | None, pages: list[int] | None = None
    ) -> StreamingResponse:
        """Download a private file.

        Args:
            uuid_: The UUID of the file.
            current_user: The current user.
            pages: The pages to download.

        Returns:
            The file from S3 or its sub document.
        """
        file_instance = await self.file_access_service.access_private_file(uuid_, current_user)
        body = await self.s3_service.download(file_instance.s3_key)

        if file_instance.s3_folder in [
            S3Folder.ADVISER_REPORT_FILE,
            S3Folder.ADVISER_EXAMPLE_IMAGE,
            S3Folder.ADVISER_REPORT_COVER,
            S3Folder.ADVISER_REPORT_PAGE_SMALL,
            S3Folder.ADVISER_REPORT_PAGE_LARGE,
        ]:
            await self.user_action_repository.create(
                UserAction(
                    user_id=current_user.id,
                    file_uuid=file_instance.uuid,
                    action="download",
                )
            )

        body = await self.pdf_service.try_sub_document(body, file_instance.ext, pages)
        return self.as_streaming_response(body, media_type=file_instance.media_type, alias=file_instance.alias)

    async def upload_file(
        self,
        file: UploadFile,
        s3_folder: S3Folder,
        alias: str | None,
        restriction: S3FolderRestriction,
        current_user: UserMe | None,
    ) -> File:
        """Upload a file.

        Args:
            file: The file to upload.
            s3_folder: The folder to upload the file to.
            alias: The alias of the file.
            restriction: The restriction of the folder.
            current_user: The current user.

        Returns:
            The uploaded file.
        """
        self.file_access_service.can_upload_file(restriction, current_user)

        alias = alias if restriction.use_alias else None

        file_instance = self._prepare_file_instance(file, restriction, s3_folder, alias, current_user)
        file_instance = await self.repository.create(file_instance)

        await self.s3_service.upload(file, file_instance.s3_key)

        if s3_folder in [
            S3Folder.ADVISER_REPORT_FILE,
            S3Folder.ADVISER_EXAMPLE_IMAGE,
            S3Folder.ADVISER_REPORT_COVER,
            S3Folder.ADVISER_REPORT_PAGE_SMALL,
            S3Folder.ADVISER_REPORT_PAGE_LARGE,
        ]:
            await self.user_action_repository.create(
                UserAction(
                    user_id=current_user.id,
                    file_uuid=file_instance.uuid,
                    action="upload",
                )
            )

        return file_instance

    async def mark_for_deletion(self, uuid_: str, current_user: UserMe | None) -> None:
        """Mark a file for deletion.

        Args:
            uuid_: The UUID of the file.
            current_user: The current user.

        Returns:
            None.
        """
        try:
            file_instance = await self.file_access_service.access_public_file(uuid_)
        except ForbiddenException:
            file_instance = await self.file_access_service.access_private_file(uuid_, current_user)

        if file_instance.company_id is None:
            self.file_access_service.can_mark_non_company_file_for_deletion(file_instance, current_user)
        else:
            self.file_access_service.can_mark_company_file_for_deletion(file_instance, current_user)

        await self.repository.update(file_instance, deleted_at=datetime.utcnow())

    async def get_file_metadata(self, uuid_: str, current_user: UserMe | None) -> File:
        """Get the file metadata from the database.

        Args:
            uuid_: The UUID of the file.
            current_user: The current user.

        Returns:
            The file metadata from the database.
        """
        try:
            return await self.file_access_service.access_public_file(uuid_)
        except ForbiddenException:
            return await self.file_access_service.access_private_file(uuid_, current_user)

    async def request_file_download(self, uuid_: str, current_user: UserMe | None) -> OneTimeAccessToken:
        """Request a file download.

        Args:
            uuid_: The UUID of the file.
            current_user: The current user.

        Returns:
            The one-time access token.
        """
        file_instance = await self.file_access_service.access_private_file(uuid_, current_user)
        return await self.one_time_access_token_repository.create(
            OneTimeAccessToken(
                file_uuid=file_instance.uuid,
            )
        )

    async def download_file_by_token(self, token: str, pages: list[int] | None = None) -> StreamingResponse:
        """Download a file by token.

        Args:
            token: The token of the file.
            pages: The pages to download.

        Returns:
            The file from S3 or its sub document.
        """
        one_time_access_token = await self.one_time_access_token_repository.get_by_token(token)

        if one_time_access_token.is_expired:
            raise OneTimeAccessTokenExpiredException

        file_instance = await self.file_repository.get_by_uuid(one_time_access_token.file_uuid)
        await self.one_time_access_token_repository.delete(one_time_access_token.id)

        body = await self.s3_service.download(file_instance.s3_key)
        body = await self.pdf_service.try_sub_document(body, file_instance.ext, pages)
        return self.as_streaming_response(
            body, media_type=file_instance.media_type, alias=file_instance.alias, is_attachment=False
        )

    async def patch_file_metadata(self, uuid_: str, update_data: FileUpdateSchema, current_user: UserMe | None) -> File:
        """Patch the file metadata.

        Args:
            uuid_: The UUID of the file.
            update_data: The data to update.
            current_user: The current user.

        Returns:
            The updated file instance.
        """
        try:
            file_instance = await self.file_access_service.access_public_file(uuid_)
        except ForbiddenException:
            file_instance = await self.file_access_service.access_private_file(uuid_, current_user)

        return await self.repository.update(file_instance, **update_data.dict(exclude_unset=True))
