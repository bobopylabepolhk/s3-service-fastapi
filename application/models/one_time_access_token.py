from datetime import datetime, timedelta

from sqlalchemy import Column, DateTime, Integer, func, text
from sqlalchemy.dialects.postgresql import UUID

from application.config import settings
from application.models.base import Base


class OneTimeAccessToken(Base):
    """One-time access token model for reading private files without authentication.

    Attributes:
        id: The ID of the token.
        token: The token.
        file_uuid: The UUID of the file.
        created_at: The creation date of the token.
    """

    __tablename__ = "one_time_access_token"

    id = Column(Integer, primary_key=True)
    token = Column(UUID(as_uuid=True), nullable=False, server_default=text("gen_random_uuid()"))
    file_uuid = Column(UUID(as_uuid=True), nullable=False)
    created_at = Column(DateTime(timezone=True), nullable=False, server_default=func.now())

    @property
    def is_expired(self) -> bool:
        """Check if the token is expired.

        Returns:
            True if the token is expired, False otherwise.
        """
        return self.created_at + timedelta(seconds=settings.ONE_TIME_ACCESS_TOKEN_TTL_SECONDS) < datetime.now(
            tz=self.created_at.tzinfo
        )
