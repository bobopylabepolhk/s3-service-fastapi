from abc import ABC
from typing import Callable, ClassVar, Literal, Type

import orjson
from httpx import AsyncClient, HTTPError, Response

from application.config import Settings
from application.exceptions.auth import AuthenticationFailedException


class PathMappable(ABC):
    path_mapping: ClassVar[dict[str, str | Callable[..., str]]]

    @classmethod
    def get_path(cls, key: str) -> str | Callable[..., str]:
        return cls.path_mapping[key]


class BaseAsyncGateway(PathMappable):
    def __init__(self, client: AsyncClient, settings: Settings):
        self.settings = settings
        self._client = client
        self._timeout = 60

    @staticmethod
    def clear_params(params: dict) -> dict:
        return {k: v for k, v in params.items() if v}

    @staticmethod
    def parse_content(payload):
        return orjson.dumps(payload, default=str)

    async def close(self):
        await self._client.aclose()

    async def call(
        self,
        path_key: str,
        path_args: dict = None,
        token: str = None,
        exception_class: Type[Exception] = AuthenticationFailedException,
        method: Literal["get", "post"] = "get",
        **kwargs,
    ) -> Response:
        """Make a request to the API.

        Args:
            path_key: The key to the path mapping.
            path_args: The arguments to pass to the path mapping function.
            token: The JWT token.
            exception_class: The exception class to raise if the request fails.
            method: The HTTP method to use.
            **kwargs: Additional keyword arguments to pass to the request.

        Returns:
            The response from the API.
        """
        if token:
            kwargs["headers"] = {**kwargs.get("headers", {}), "Authorization": f"Bearer {token}"}

        path = self.get_path(path_key)
        if callable(path) and not path_args:
            raise ValueError("path_args must be provided when path is a callable")
        if callable(path):
            path = path(**path_args)

        method = getattr(self._client, method)
        response = await method(path, **kwargs)

        try:
            response.raise_for_status()
        except HTTPError:
            if exception_class.__name__ == "AuthenticationFailedException":
                raise exception_class(
                    f"Failed to call {self._client.base_url}{path}. Status code: {response.status_code}"
                )
            raise exception_class

        return response
