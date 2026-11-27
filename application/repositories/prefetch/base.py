import abc
from typing import Generic, TypeVar

T = TypeVar("T")


class BasePrefetch(abc.ABC, Generic[T]):
    """Base class for prefetching related entities."""

    @abc.abstractmethod
    def prefetch_related(self, related: set[str] | None = None) -> list:
        """Needs overrides to specify the related entities to prefetch.

        Args:
            related: the names of related entities to prefetch.

        Returns:
            None

        Raises:
            NotImplementedError: if the method is not overridden.
        """
        raise NotImplementedError
