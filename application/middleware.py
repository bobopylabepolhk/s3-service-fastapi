import base64
from typing import Tuple

from asyncache import cached as async_cached
from cachetools import TTLCache
from fastapi.responses import JSONResponse
from fastapi.security.utils import get_authorization_scheme_param
from starlette.authentication import AuthenticationBackend, AuthenticationError
from starlette.middleware.authentication import AuthenticationMiddleware
from starlette.requests import HTTPConnection
from typing_extensions import override

from application.api.dependencies.restriction import s3_folder_restrictions_list
from application.config import settings
from application.constants import UNPROTECTED_PATHS
from application.exceptions.auth import AuthenticationFailedException
from application.exceptions.base import WrappedHTTPException
from application.gateways.bau import BAUGateway, UserMe
from application.gateways.mixins import bau_service_client
from application.utils.auth import verify_hash


class CustomAuthBackend(AuthenticationBackend):
    @async_cached(TTLCache(maxsize=float("inf"), ttl=settings.PERMISSIONS_CACHE_STD_TTL))
    async def _fetch_authenticated_user(self, token: str) -> UserMe:
        """Fetch the authenticated user from the bau service using Bearer Token and cache the result.

        Args:
            token: the JWT token.

        Returns:
            the user's JWT payload.

        Raises:
            AuthenticationError: if the user is not authenticated.
        """
        bau_gateway = BAUGateway(bau_service_client, settings)
        return await bau_gateway.fetch_my_user(token=token)

    @staticmethod
    def _get_service_user() -> UserMe:
        """Create a service user with all permissions.

        Returns:
            the service user.
        """
        permissions = []
        for restriction in s3_folder_restrictions_list:
            permissions.extend(restriction.delete_permissions)
            permissions.extend(restriction.upload_permissions)
        return UserMe(id=1_000_000_000, company_id=1_000_000_000, active_permissions_names=permissions)

    async def authenticate(self, conn: HTTPConnection) -> Tuple[bool, UserMe | None]:
        """Override the authenticate method to handle JWT authentication.

        Args:
            conn: the HTTP connection object.

        Returns:
            a boolean and the user's JWT payload or None.
        """
        if any(path in conn.url.path for path in UNPROTECTED_PATHS):
            return True, None

        auth_header = conn.headers.get(settings.AUTH_HEADER_NAME)
        auth_cookie = conn.cookies.get(settings.AUTH_COOKIE_NAME)
        auth_cookie = f"Bearer {auth_cookie}" if auth_cookie else None
        authorization = auth_header or auth_cookie

        if not authorization:
            return False, None

        scheme, credentials = get_authorization_scheme_param(authorization)
        if not (scheme or credentials):
            raise AuthenticationError("Invalid authorization header")

        if scheme.lower() == "basic":
            decoded = base64.b64decode(credentials).decode("ascii")
            username, _, password = decoded.partition(":")
            saved_password = settings.SERVICES_CREDENTIALS.get(username)
            if not verify_hash(password, saved_password):
                raise AuthenticationError("Invalid credentials for basic auth (service authentication)")
            return True, self._get_service_user()

        if scheme.lower() != "bearer":
            raise AuthenticationError("Invalid authorization scheme")

        try:
            user = await self._fetch_authenticated_user(credentials)
        except WrappedHTTPException as e:
            raise AuthenticationError(e)

        return True, user


class CustomAuthenticationMiddleware(AuthenticationMiddleware):
    @staticmethod
    @override
    def default_on_error(conn: HTTPConnection, exc: AuthenticationError) -> JSONResponse:
        return AuthenticationFailedException(str(exc)).as_json_response()
