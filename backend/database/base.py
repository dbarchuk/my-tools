from datetime import UTC, datetime

from fastapi import HTTPException, status
from sqlalchemy import exists as sa_exists
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy.types import DateTime


def utcnow() -> datetime:
    return datetime.now(UTC)


class Base(DeclarativeBase):
    @classmethod
    async def get_or_404(cls, session: AsyncSession, record_id: str | None = None, **filters: object) -> "Base":
        if record_id is not None:
            record = await session.get(cls, record_id)
        else:
            result = await session.execute(select(cls).filter_by(**filters))
            record = result.scalar_one_or_none()
        if record is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)
        return record

    @classmethod
    async def find(cls, session: AsyncSession, **filters: object) -> list["Base"]:
        result = await session.execute(select(cls).filter_by(**filters))
        return list(result.scalars().all())

    @classmethod
    async def list(cls, session: AsyncSession) -> list["Base"]:
        result = await session.execute(select(cls))
        return list(result.scalars().all())

    @classmethod
    async def create(cls, session: AsyncSession, **kwargs: object) -> "Base":
        record = cls(**kwargs)
        session.add(record)
        await session.commit()
        await session.refresh(record)
        return record

    @classmethod
    async def exists(cls, session: AsyncSession, **filters: object) -> bool:
        result = await session.execute(sa_exists(select(cls).filter_by(**filters)).select())
        return result.scalar() or False


class CreatedAtUpdatedAtMixin:
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=utcnow)
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=utcnow, onupdate=utcnow)


class SoftDeletableMixin:
    deleted_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), default=None)
