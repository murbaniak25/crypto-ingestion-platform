from datetime import datetime
from uuid import UUID

from pydantic import AwareDatetime, BaseModel, ConfigDict, Field, model_validator

from crypto_ingestion_platform.db.models.enums import TaskStatus


class IngestionTaskRequest(BaseModel):
    symbol: str = Field(min_length=1)
    interval: str
    start_time: AwareDatetime
    end_time: AwareDatetime

    @model_validator(mode="after")
    def validate_time_range(self):
        if self.start_time >= self.end_time:
            raise ValueError("Start time must be before end time")
        return self


class IngestionTaskResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    symbol: str
    interval: str
    start_time: datetime
    end_time: datetime
    status: TaskStatus
    created_at: datetime
