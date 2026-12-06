from uuid import UUID

from sqlalchemy.ext.asyncio import AsyncSession

from crypto_ingestion_platform.db.models import IngestionTask
from crypto_ingestion_platform.schemas.ingestion_tasks import IngestionTaskRequest


async def create_task(db: AsyncSession, task: IngestionTaskRequest):
    new_task = IngestionTask(
        symbol=task.symbol,
        interval=task.interval,
        start_time=task.start_time,
        end_time=task.end_time,
    )

    db.add(new_task)
    await db.commit()

    return new_task


async def get_task(db: AsyncSession, uuid: UUID):
    result = await db.get(IngestionTask, uuid)
    return result
