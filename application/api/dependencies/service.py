from typing import Callable, Type, TypeVar

from fastapi import Depends, Request
from sqlalchemy.ext.asyncio import AsyncSession

from application.api.dependencies.base import get_settings
from application.api.dependencies.database import get_session
from application.config import Settings

T = TypeVar("T")


def get_service(service: Type[T]) -> Callable[..., T]:
    """Return a function that instantiates a service.

    Args:
        service: Service to instantiate.

    Returns:
        Function that instantiates a service.
    """

    def _instantiate_service(
        request: Request,
        session: AsyncSession = Depends(get_session),
        settings: Settings = Depends(get_settings),
    ) -> T:
        """Return instantiated service with db session, settings and container.

        Args:
            request: FastAPI request object.
            session: AsyncSession from SQLAlchemy.
            settings: Application settings.

        Returns:
            Instantiated service.
        """
        return service(session=session, settings=settings, container=request.state)

    return _instantiate_service
