from datetime import datetime
from zoneinfo import ZoneInfo

from pydantic import BaseModel, model_validator


def remove_dunder(str_: str) -> str:
    """Remove double underscores from a string.

    Args:
        str_: the string to remove double underscores from.

    Returns:
        str: the string with double underscores removed.
    """
    return str_.replace("__", "_")


def convert_datetime_to_gmt(dt: datetime) -> str:
    """Convert a datetime to a string in GMT format.

    Args:
        dt: the datetime to convert.

    Returns:
        str: the datetime as a string in GMT format.
    """
    if not dt.tzinfo:
        dt = dt.replace(tzinfo=ZoneInfo("UTC"))

    return dt.strftime("%Y-%m-%dT%H:%M:%S%z")


class ORJSONModel(BaseModel):
    """Base model for all Pydantic models in the application."""

    class Config:
        """Pydantic model configuration.

        Attributes:
            json_encoders: the custom JSON encoders to use for serialization.
        """

        json_encoders = {datetime: convert_datetime_to_gmt, str: remove_dunder}

    @classmethod
    @model_validator(mode="after")
    def set_null_microseconds(cls) -> dict:
        """Set microseconds to 0 for all datetime fields.

        Returns:
            the data with microseconds set to 0 for all datetime fields.
        """

        datetime_fields = {k: v.replace(microsecond=0) for k, v in cls.__dict__.items() if isinstance(k, datetime)}

        cls.__dict__.update(datetime_fields)

        return cls.__dict__
