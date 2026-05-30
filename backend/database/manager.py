from collections.abc import AsyncGenerator
from pathlib import Path

from pydantic import PostgresDsn
from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine

from backend.config import settings
from backend.logger import logger


class DatabaseManager:
    DEFAULT_SQLITE_PATH = Path("backend/database.sqlite")

    def __init__(
        self,
        *,
        echo: bool = False,
        pool_size: int = 10,
        max_overflow: int = 20,
    ) -> None:
        engine_kwargs = {
            "echo": echo,
            "pool_pre_ping": True,
        }
        database_url = str(settings.database_url) if settings.database_url else None

        if not database_url:
            logger.info("No Database URL attached, using SQLite")
            self.DEFAULT_SQLITE_PATH.parent.mkdir(parents=True, exist_ok=True)
            database_url = (
                f"sqlite+aiosqlite:///{self.DEFAULT_SQLITE_PATH.absolute()}"
            )
        engine_kwargs.update(
            pool_size=pool_size,
            max_overflow=max_overflow,
        )

        self.engine = create_async_engine(
            database_url,
            **engine_kwargs,
        )

        self.session_factory = async_sessionmaker(
            bind=self.engine,
            class_=AsyncSession,
            expire_on_commit=False,
            autoflush=False,
        )

    async def dispose(self) -> None:
        await self.engine.dispose()

    async def healthcheck(self) -> bool:
        try:
            async with self.engine.connect() as conn:
                await conn.execute(text("SELECT 1"))
            return True
        except Exception:
            logger.error("Database not connected, check credentials")
            raise

    async def session(self) -> AsyncGenerator[AsyncSession]:
        async with self.session_factory() as session:
            yield session
