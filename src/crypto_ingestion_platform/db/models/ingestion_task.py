from datetime import datetime
from uuid import UUID, uuid4

from sqlalchemy import DateTime, Enum, ForeignKey, func
from sqlalchemy.orm import Mapped, mapped_column

from crypto_ingestion_platform.db.base import Base
from crypto_ingestion_platform.db.models.enums import TaskStatus


class IngestionTask(Base):
    __tablename__ = "ingestion_tasks"

    id: Mapped[UUID] = mapped_column(primary_key=True, default=uuid4)

    symbol: Mapped[str]
    interval: Mapped[str]

    start_time: Mapped[datetime] = mapped_column(DateTime(timezone=True))
    end_time: Mapped[datetime] = mapped_column(DateTime(timezone=True))

    status: Mapped[TaskStatus] = mapped_column(
        Enum(
            TaskStatus,
            values_callable=lambda enum: [item.value for item in enum],
            native_enum=False,
            create_constraint=True,
            name="task_status",
        ),
        default=TaskStatus.PENDING,
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
    )
    started_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    finished_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))

    error_message: Mapped[str | None]

    user_id: Mapped[int | None] = mapped_column(ForeignKey("users.id"))
