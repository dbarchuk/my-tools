from sqlalchemy import Boolean, ForeignKey, Index, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from backend.database.base import Base, CreatedAtUpdatedAtMixin, SoftDeletableMixin
from backend.database.utils import new_ulid


class Note(CreatedAtUpdatedAtMixin, SoftDeletableMixin, Base):
    __tablename__ = "notes"

    id: Mapped[str] = mapped_column(String(26), primary_key=True, default=new_ulid)
    created_by_id: Mapped[str] = mapped_column(String(26), ForeignKey("users.id", ondelete="CASCADE"), index=True)
    content: Mapped[str] = mapped_column(Text)
    is_public: Mapped[bool] = mapped_column(Boolean, default=False, index=True)

    created_by: Mapped["User"] = relationship(back_populates="notes")  # noqa: F821

    __table_args__ = (Index("ix_notes_created_by_id_is_public", "created_by_id", "is_public"),)
