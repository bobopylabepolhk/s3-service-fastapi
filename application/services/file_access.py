from application.api.dependencies.restriction import S3FolderRestriction, get_restriction
from application.exceptions.auth import AuthenticationRequiredException
from application.exceptions.base import ForbiddenException, NotFoundException
from application.gateways.bau import UserMe
from application.mixins.services import FileAccessServiceMixin
from application.models.file import File
from application.repositories.file import FileRepository


class FileAccessService(FileAccessServiceMixin):
    @property
    def repository(self) -> FileRepository:
        return self.file_repository

    async def access_public_file(self, uuid_: str) -> File:
        """Check if the current user can access a public file.

        Args:
            uuid_: The UUID of the file.

        Returns:
            The file instance.
        """
        file_instance = await self.repository.get_by_uuid(uuid_)

        if not file_instance:
            raise NotFoundException(entity_name="file", pk=uuid_, key_name="UUID")

        if not file_instance.is_public:
            raise ForbiddenException

        return file_instance

    async def access_private_file(self, uuid_: str, current_user: UserMe | None) -> File:
        """Check if the current user can access a private file.

        Args:
            uuid_: The UUID of the file.
            current_user: The current user.

        Returns:
            The file instance.

        Raises:
            AuthenticationRequiredException: If the current user is not authenticated.
            ForbiddenException: If the current user does not have the required permissions.
            NotFoundException: If the file does not exist.
        """
        file_instance = await self.repository.get_by_uuid(uuid_)

        if not file_instance:
            raise NotFoundException(entity_name="file", pk=uuid_, key_name="UUID")

        if current_user is None:
            raise AuthenticationRequiredException

        if file_instance.company_id is not None and file_instance.company_id != current_user.company_id:
            raise ForbiddenException

        return file_instance

    @staticmethod
    def can_upload_file(restriction: S3FolderRestriction, current_user: UserMe | None) -> bool:
        """Check if the current user can upload a file to the given folder.

        Args:
            restriction: The restriction of the folder.
            current_user: The current user.

        Raises:
            AuthenticationRequiredException: If the current user is not authenticated.
            ForbiddenException: If the current user does not have the required permissions.
        """
        if current_user is None:
            raise AuthenticationRequiredException

        if not restriction.upload_permissions.issubset(current_user.permissions):
            raise ForbiddenException

    @staticmethod
    def can_mark_non_company_file_for_deletion(file_instance: File, current_user: UserMe | None) -> None:
        """Check if the current user can mark a non-company file for deletion.

        Non-company files are public and private files that don't have a company ID.
        They have been uploaded by the etOso team and can be deleted by people with the mark file deletion permission.

        Args:
            file_instance: The file instance.
            current_user: The current user.

        Returns:
            None.

        Raises:
            ForbiddenException: If the current user does not have the required permissions.
        """
        if file_instance.company_id is not None:
            raise ForbiddenException

        if current_user is None:
            raise AuthenticationRequiredException

        restriction = get_restriction(file_instance.s3_folder)
        if not restriction.delete_permissions.issubset(current_user.permissions):
            raise ForbiddenException

    @staticmethod
    def can_mark_company_file_for_deletion(file_instance: File, current_user: UserMe | None) -> None:
        """Check if the current user can mark a company file for deletion.

        Only members of the same company can mark private files for deletion.

        Args:
            file_instance: The file instance.
            current_user: The current user.

        Returns:
            None.

        Raises:
            ForbiddenException: If the current user does not have the required permissions.
        """

        if file_instance.is_public or file_instance.company_id is None:
            raise ForbiddenException

        if current_user is None:
            raise AuthenticationRequiredException

        if file_instance.company_id != current_user.company_id:
            raise ForbiddenException

        restriction = get_restriction(file_instance.s3_folder)
        if not restriction.delete_permissions.issubset(current_user.permissions):
            raise ForbiddenException
