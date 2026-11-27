import abc
from typing import Any, Generic, TypeVar

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.sql import CompoundSelect, Delete, Select, Update

T = TypeVar("T")


class BaseRepository(abc.ABC, Generic[T]):
    """Base class for accessing the database session directly."""

    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    async def save(self, obj: T) -> T:
        """Perform save and refresh to get the updated object.

        Args:
            obj: the object to save.

        Returns:
            the saved object.
        """
        self.session.add(obj)
        await self.session.flush()
        await self.session.refresh(obj)
        return obj

    async def bulk_save(self, objs: list[T], do_refresh: bool = False) -> list[T] | None:
        """Bulk save and refresh to get the updated objects.

        Args:
            objs: the objects to save.
            do_refresh: whether to refresh the objects.

        Returns:
            the saved objects.
        """
        self.session.add_all(objs)
        await self.session.flush()

        # Inefficient!
        if do_refresh:
            for obj in objs:
                await self.session.refresh(obj)
            return objs

    async def one_or_none(self, statement: Select) -> T | None:
        """Return just one result or None.

        Args:
            statement: the select statement.

        Returns:
            the result or None.
        """
        return (await self.session.execute(statement)).scalars().one_or_none()

    async def add_all(self, objs: list[T]) -> None:
        """Bulk add objects to the session.

        Args:
            objs: the objects to add.

        Returns:
            None
        """
        self.session.add_all(objs)

    async def all(self, statement: Select | CompoundSelect) -> list[T]:
        """Return all results from the statement.

        Args:
            statement: the select statement.

        Returns:
            the list of results.
        """
        return (await self.session.execute(statement)).scalars().all()

    async def execute(self, statement: Select | Update | Delete) -> Any:
        """Execute the statement.

        Args:
            statement: the statement to execute.

        Returns:
            the result of the execution.
        """
        return await self.session.execute(statement)

    async def first(self, statement: Select) -> T | None:
        """Return the first result or None.

        Args:
            statement: the select statement.

        Returns:
            the result or None.
        """
        return (await self.session.execute(statement)).scalars().first()
