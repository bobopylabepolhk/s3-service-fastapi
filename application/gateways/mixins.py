from httpx import AsyncClient

from application.config import settings
from application.gateways.bau.gateway import BAUGateway
from application.services.base import BaseService

bau_service_client = AsyncClient(
    base_url=f"{settings.DEPLOYED_URL}{settings.BAU_SERVICE_ROOT_PATH}",
    timeout=settings.BAU_SERVICE_TIMEOUT,
)


class BAUGatewayMixin(BaseService):
    """Mixin for BAU Gateway."""

    @property
    def bau_gateway(self) -> BAUGateway:
        """Create a BAU Gateway instance."""
        return self.gateway_factory(BAUGateway, bau_service_client)
