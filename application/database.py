from typing import Any

import orjson
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine
from sqlalchemy.orm import sessionmaker

from application.config import settings
from application.constants import ASYNC_POSTGRES_URL


def _serialize(obj: Any) -> str:
    """Serialize an object to string for postgres async connection using orjson.

    Args:
        obj: any serializable object.

    Returns:
        the serialized object.
    """
    return orjson.dumps(obj, option=orjson.OPT_NAIVE_UTC, default=str).decode()


async_engine = create_async_engine(
    ASYNC_POSTGRES_URL,
    pool_pre_ping=True,
    json_serializer=_serialize,
    # Asyncpg has an `issue <https://github.com/MagicStack/asyncpg/issues/727>`
    connect_args={"server_settings": {"jit": "off"}},
    pool_size=settings.POOL_SIZE,
    max_overflow=settings.MAX_OVERFLOW,
)

AsyncSessionLocal = sessionmaker(bind=async_engine, expire_on_commit=False, class_=AsyncSession)
