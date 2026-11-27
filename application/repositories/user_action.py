from application.models.user_action import UserAction
from application.repositories.base import BaseRepository


class UserActionRepository(BaseRepository[UserAction]):
    """The repository for UserAction model."""

    async def create(self, user_action: UserAction) -> UserAction:
        """Create a new user action.

        Args:
            user_action: the user action to create.

        Returns:
            the created user action.
        """
        return await self.save(user_action)
