from typing import Annotated
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from crypto_ingestion_platform.db.session import get_db
from crypto_ingestion_platform.schemas.ingestion_tasks import (
    IngestionTaskRequest,
    IngestionTaskResponse,
)
from crypto_ingestion_platform.services.ingestion_tasks import (
    create_task as create_task_service,
)
from crypto_ingestion_platform.services.ingestion_tasks import (
    get_task as get_task_service,
)

router = APIRouter()


@router.post("/", response_model=IngestionTaskResponse, status_code=201)
async def create_task(
    task: IngestionTaskRequest, db: Annotated[AsyncSession, Depends(get_db)]
):
    return await create_task_service(db=db, task=task)


@router.get("/{uuid}", response_model=IngestionTaskResponse)
async def get_task(uuid: UUID, db: Annotated[AsyncSession, Depends(get_db)]):
    task = await get_task_service(db=db, uuid=uuid)
    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")
    return task
