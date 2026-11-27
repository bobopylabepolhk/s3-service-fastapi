from uuid import UUID

from sqlalchemy import delete, select

from application.models import OneTimeAccessToken
from application.repositories.base import BaseRepository


class OneTimeAccessTokenRepository(BaseRepository[OneTimeAccessToken]):
    """The repository for OneTimeAccessToken model."""

    async def create(self, one_time_access_token: OneTimeAccessToken) -> OneTimeAccessToken:
        """Create a new one-time access token.

        Args:
            one_time_access_token: the one-time access token to create.

        Returns:
            the created one-time access token.
        """
        return await self.save(one_time_access_token)

    async def get_by_token(self, token: str) -> OneTimeAccessToken | None:
        """Get a one-time access token by token.

        Args:
            token: the token.

        Returns:
            the one-time access token if found, None otherwise.
        """
        try:
            token = UUID(token)
        except ValueError:
            return None
        statement = select(OneTimeAccessToken).filter(OneTimeAccessToken.token == token)
        return await self.one_or_none(statement)

    async def delete(self, pk: int) -> None:
        """Delete a one-time access token.

        Args:
            pk: the primary key of the one-time access token.

        Returns:
            None.
        """
        statement = delete(OneTimeAccessToken).filter(OneTimeAccessToken.id == pk)
        await self.execute(statement)
