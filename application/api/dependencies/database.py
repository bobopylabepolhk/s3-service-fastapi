from asyncio import shield
from typing import AsyncGenerator

from sqlalchemy.exc import DBAPIError
from sqlalchemy.ext.asyncio import AsyncSession

from application.database import AsyncSessionLocal


async def get_session() -> AsyncGenerator[AsyncSession, None]:
    """Get new async session connection.

    The session is a dependency that will be used in the repository layer to
    interact with the database. It is created and closed in the same scope
    to ensure that the session is closed after the request is finished.

    Yields:
        New database async session.

    Raises:
        DBAPIError: Raised when the execution of a database operation fails.
    """
    session: AsyncSession = AsyncSessionLocal()
    # TODO add logger call on DBAPIError and other Exceptions
    try:
        yield session
        await session.commit()
    except DBAPIError as e:
        await session.rollback()
        raise e
    except Exception:
        await session.rollback()
        raise
    finally:
        if session:
            await shield(session.close())
