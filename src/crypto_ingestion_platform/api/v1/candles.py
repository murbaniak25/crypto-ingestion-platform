from datetime import datetime
from typing import Annotated

from fastapi import APIRouter, Depends, Query, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from crypto_ingestion_platform.db.session import get_db
from crypto_ingestion_platform.schemas.candles import CandleResponse
from crypto_ingestion_platform.services.candles import get_candles as fetch_candles


router = APIRouter()


# getting list of candles
@router.get("/", response_model=list[CandleResponse])
async def get_candles(
    db: Annotated[AsyncSession, Depends(get_db)],
    symbol: Annotated[str, Query(min_length=1)],
    interval: str,
    start: datetime,
    end: datetime,
    limit: Annotated[int, Query(ge=1, le=1000)] = 100,
):
    if start >= end:
        raise HTTPException(
            status_code=422,
            detail="start must be earlier then end"
        )

    return await fetch_candles(
        db=db, symbol=symbol, interval=interval, start=start, end=end, limit=limit
    )
