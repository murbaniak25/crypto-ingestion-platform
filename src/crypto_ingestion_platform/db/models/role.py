from typing import TYPE_CHECKING

from sqlalchemy.orm import Mapped, mapped_column, relationship

from crypto_ingestion_platform.db.base import Base

if TYPE_CHECKING:
    from crypto_ingestion_platform.db.models import (
        User,  # for IDE and unresolved reference
    )


class Role(Base):
    __tablename__ = "roles"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(unique=True)

    users: Mapped[list[User]] = relationship(back_populates="role")
