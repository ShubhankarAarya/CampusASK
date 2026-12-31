from collections.abc import AsyncGenerator
from functools import lru_cache

from sqlalchemy.ext.asyncio import (
    AsyncSession,
    async_sessionmaker,
    create_async_engine,
)

from app.core.config import get_settings


@lru_cache
def get_engine():
    """Create the async database engine on first use."""
    database_url = get_settings().database_url
    if not database_url:
        raise RuntimeError(
            "CAMPUSASK_DATABASE_URL is not configured. Set it in backend/.env."
        )
    return create_async_engine(database_url, pool_pre_ping=True)


@lru_cache
def get_session_factory():
    return async_sessionmaker(get_engine(), expire_on_commit=False)


async def get_db_session() -> AsyncGenerator[AsyncSession, None]:
    async with get_session_factory()() as session:
        yield session
