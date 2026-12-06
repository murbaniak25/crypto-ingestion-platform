from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict

from crypto_ingestion_platform.db.models.enums import TaskStatus


class IngestionTaskRequest(BaseModel):
    symbol: str
    interval: str
    start_time: datetime
    end_time: datetime


class IngestionTaskResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    symbol: str
    interval: str
    start_time: datetime
    end_time: datetime
    status: TaskStatus
    created_at: datetime
