from sqlalchemy import Column, DateTime, Integer, String, func
from sqlalchemy.dialects.postgresql import UUID

from application.models.base import Base


class UserAction(Base):
    """The model for the user_action table.

    Attributes:
        id: The unique identifier for the user action.
        user_id: The ID of the user who performed the action.
        file_uuid: The UUID of the file the action was performed on.
        action: The action that was performed.
        created_at: The date and time when the action was performed.
    """

    __tablename__ = "user_action"

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, nullable=False)
    file_uuid = Column(UUID(as_uuid=True), nullable=False)
    action = Column(String, nullable=False)
    created_at = Column(DateTime(timezone=True), nullable=False, server_default=func.now())
