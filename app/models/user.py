from datetime import datetime, timezone
from typing import TYPE_CHECKING

from sqlalchemy import Boolean, String, DateTime, ForeignKey, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base

# durning runtime TYPE_CHECKING is false so the import is skipped thus avoiding circular dependency
if TYPE_CHECKING:
    from app.models.user import User

# tells how python class task represents database table "tasks"
class Task(Base):
    __tablename__="tasks"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    title: Mapped[int] = mapped_column(String(150), index=True)
    description: Mapped[str | None] = mapped_column(Text, nullable=True)
    completed: Mapped[bool] = mapped_column(Boolean, default=False)
    owner_id: Mapped[int] = mapped_column(ForeignKey("users.id"), index=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=lambda: datetime.now(timezone.utc)
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), 
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc), 
    )

    owner: Mapped["User"] = relationship(back_populates="tasks")
    