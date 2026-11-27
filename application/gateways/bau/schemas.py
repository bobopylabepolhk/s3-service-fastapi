from pydantic import Field, PositiveInt

from application.schemas.base import ORJSONModel


class UserMe(ORJSONModel):
    id: PositiveInt
    company_id: PositiveInt
    permissions: list[str] = Field(alias="active_permissions_names")
