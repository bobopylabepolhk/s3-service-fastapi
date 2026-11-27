from sqlalchemy import Boolean, Column, DateTime, Integer, String, func, text
from sqlalchemy.dialects.postgresql import UUID

from application.constants import S3Folder
from application.models.base import Base


class File(Base):
    """The model for the file table.

    Attributes:
        uuid (UUID): The primary key of the table, a UUID, b-tree indexed.
        is_public (bool): Whether the file is public or not.
        company_id (int | None): The company ID that the file belongs to.
        s3_key (str): The key of the file in S3.
        filename (str): The name of the file (part before the dot).
        ext (str): The extension of the file (part after the dot).
        media_type (str): The MIME type of the file (Content-type).
        size_bytes (int): The size of the file in bytes.
        alias (str | None): The alias of the file.
        created_at (DateTime): The date and time when the file was created.
        deleted_at (DateTime): The date and time when the file was deleted.
    """

    __tablename__ = "file"

    uuid = Column(UUID(as_uuid=True), primary_key=True, server_default=text("gen_random_uuid()"))

    is_public = Column(Boolean, nullable=False)
    company_id = Column(Integer)

    s3_key = Column(String, nullable=False)
    filename = Column(String, nullable=False)
    ext = Column(String, nullable=False)
    media_type = Column(String, nullable=False)
    size_bytes = Column(Integer, nullable=False)

    alias = Column(String)

    created_at = Column(DateTime(timezone=True), nullable=False, server_default=func.now())
    deleted_at = Column(DateTime(timezone=True))

    @property
    def s3_folder(self) -> S3Folder | None:
        """Get the S3 folder of the file.

        Returns:
            The S3 folder of the file.
        """
        try:
            return S3Folder(self.s3_key.split("/")[0])
        except (ValueError, IndexError):
            return None
