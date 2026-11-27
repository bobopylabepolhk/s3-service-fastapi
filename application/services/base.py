from typing import Type, TypeVar

from sqlalchemy.ext.asyncio import AsyncSession
from starlette.datastructures import State

from application.config import Settings

T = TypeVar("T")


class BaseService:
    """Base class for creating service instances."""

    def __init__(
        self,
        container: State,
        session: AsyncSession,
        settings: Settings,
    ):
        self.session = session
        self.settings = settings
        self._container = container

    @staticmethod
    def placeholder(cls: Type[T]) -> str:
        return f"_{cls.__name__}"

    def factory(self, cls: Type[T]) -> T:
        """Create a service instance via factory.

        Args:
            cls: The service class.

        Returns:
            The service instance.
        """
        placeholder = self.placeholder(cls)
        if not hasattr(self._container, placeholder):
            setattr(
                self._container,
                placeholder,
                cls(
                    session=self.session,
                    settings=self.settings,
                    container=self._container,
                ),
            )

        return getattr(self._container, placeholder)

    def repo_factory(self, cls: Type[T]) -> T:
        """Create a repository instance via factory.

        Args:
            cls: The repository class.

        Returns:
            The repository instance.
        """
        placeholder = self.placeholder(cls)
        if not hasattr(self._container, placeholder):
            setattr(
                self._container,
                placeholder,
                cls(session=self.session),
            )

        return getattr(self._container, placeholder)

    def gateway_factory(self, cls: Type[T], client) -> T:
        """
        Create a gateway instance via factory.

        Args:
            cls: The gateway class.
            client: The client instance.

        Returns:
            The gateway instance.
        """
        placeholder = self.placeholder(cls)
        if not hasattr(self._container, placeholder):
            setattr(
                self._container,
                placeholder,
                cls(client=client, settings=self.settings),
            )

        return getattr(self._container, placeholder)
