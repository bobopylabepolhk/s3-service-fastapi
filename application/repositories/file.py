from typing import Any
from uuid import UUID

from sqlalchemy import select

from application.models.file import File
from application.repositories.base import BaseRepository


class FileRepository(BaseRepository[File]):
    """The repository for File model."""

    async def create(self, file: File) -> File:
        """Create a new file.

        Args:
            file: the file to create.

        Returns:
            the created file.
        """
        return await self.save(file)

    async def get_by_uuid(self, uuid: str | UUID) -> File | None:
        """Select a file by its uuid.

        Args:
            uuid: the uuid of the file (as str or UUID).

        Returns:
            the file with the given uuid or None if not found.
        """
        if not isinstance(uuid, UUID):
            try:
                uuid = UUID(str(uuid))
            except ValueError:
                return None
        statement = select(File).filter(File.uuid == uuid)
        return await self.one_or_none(statement)

    async def update(self, file_instance: File, **fields: dict[str, Any]) -> File:
        """Update a file instance.

        Args:
            file_instance: the file instance to update.
            fields: the fields to update.

        Returns:
            the updated file instance.
        """
        for field, value in fields.items():
            setattr(file_instance, field, value)

        return await self.save(file_instance)
