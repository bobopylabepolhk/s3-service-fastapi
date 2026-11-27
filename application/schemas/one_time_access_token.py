from datetime import datetime
from uuid import UUID

from pydantic import PositiveInt

from application.schemas.base import ORJSONModel


class OneTimeAccessTokenRetrieveSchema(ORJSONModel):
    """Schema for retrieving a one-time access token."""

    id: PositiveInt
    token: UUID
    file_uuid: UUID
    created_at: datetime

    class Config:
        from_attributes = True
