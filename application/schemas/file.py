from datetime import datetime
from uuid import UUID

from pydantic import PositiveInt

from application.schemas.base import ORJSONModel


class FileRetrieveSchema(ORJSONModel):
    """Schema for retrieving a file."""

    uuid: UUID
    is_public: bool
    company_id: PositiveInt | None

    s3_key: str
    filename: str
    ext: str
    media_type: str
    size_bytes: PositiveInt

    alias: str | None

    created_at: datetime
    deleted_at: datetime | None

    class Config:
        from_attributes = True


class FileUpdateSchema(ORJSONModel):
    """Schema for updating a file."""

    company_id: PositiveInt
