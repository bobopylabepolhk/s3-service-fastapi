from functools import lru_cache
from typing import Callable, Union

from fastapi import Security
from fastapi.security import HTTPBasic, HTTPBearer
from starlette.requests import Request

from application.config import Settings, settings

bearer = HTTPBearer()
basic = HTTPBasic()


@lru_cache()
def get_settings() -> Settings:
    """Get the application settings as a dependency.

    Returns:
        Instance of the application settings.
    """
    return Settings()


async def bearer_required(_=Security(bearer)) -> None:
    """Check if the user is authenticated via the Bearer Token.

    In order to authenticate and consume the API via Swagger, we must have this
    function and call it as a dependency in target endpoints.

    Returns:
        None
    """


async def basic_required(_=Security(basic)) -> None:
    """Check if the user is authenticated via the Basic Auth.

    In order to authenticate and consume the API via Swagger, we must have this
    function and call it as a dependency in target endpoints.

    Returns:
        None
    """


async def bearer_or_cookie_required(request: Request) -> Union[Callable, None]:
    """Check if the user is authenticated via the Cookie or the Bearer Token.

    In order to authenticate and consume the API via Swagger, we must have this
    function and call it as a dependency in target endpoints.

    Args:
        request: The request instance.

    Returns:
        The bearer_required function or None.
    """
    if request.cookies.get(settings.AUTH_COOKIE_NAME):
        return

    return bearer_required
