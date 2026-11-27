from pydantic import parse_obj_as

from application.gateways.base import BaseAsyncGateway
from application.gateways.bau.schemas import UserMe


class BAUGateway(BaseAsyncGateway):
    """Gateway for the BAU service API."""

    path_mapping = {
        "user": "/users/me",
        "company": "/companies/me",
    }

    async def fetch_my_user(self, token: str) -> UserMe:
        """Fetch the current user from the BAU service.

        Args:
            token: The user's JWT Bearer token.

        Returns:
            The current user.
        """
        response = await self.call("user", token=token)
        data = {"token": token, **response.json()}
        return parse_obj_as(UserMe, data)
