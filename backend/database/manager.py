from collections.abc import AsyncGenerator
from pathlib import Path

from sqlalchemy.ext.asyncio import (
    AsyncSession,
    async_sessionmaker,
    create_async_engine,
)
from sqlalchemy import text



class DatabaseManager:
    DEFAULT_SQLITE_PATH = Path("backend/database.sqlite")

    def __init__(
        self,
        database_url: str | None = None,
        *,
        echo: bool = False,
        pool_size: int = 10,
        max_overflow: int = 20,
    ) -> None:
        if not database_url:
            self.DEFAULT_SQLITE_PATH.parent.mkdir(parents=True, exist_ok=True)
            database_url = (
                f"sqlite+aiosqlite:///{self.DEFAULT_SQLITE_PATH.absolute()}"
            )

        engine_kwargs = {
            "echo": echo,
            "pool_pre_ping": True,
        }

        # SQLite does not support pool_size/max_overflow
        if not database_url.startswith("sqlite"):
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
            print("Database connected")
            return True
        except Exception:
            print("Database NOT connected")
            raise

    async def session(self) -> AsyncGenerator[AsyncSession, None]:
        async with self.session_factory() as session:
            yield session