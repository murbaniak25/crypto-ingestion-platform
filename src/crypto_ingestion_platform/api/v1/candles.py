from datetime import datetime
from typing import Annotated

from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from crypto_ingestion_platform.db.session import get_db
from crypto_ingestion_platform.schemas.candles import CandleResponse
from crypto_ingestion_platform.services.candles import get_candles as fetch_candles

router = APIRouter()


# getting list of candles
@router.get("/", response_model=list[CandleResponse])
async def get_candles(
    db: Annotated[AsyncSession, Depends(get_db)],
    symbol: str,
    interval: str,
    start: datetime,
    end: datetime,
    limit: int = 100,
):
    return await fetch_candles(
        db=db, symbol=symbol, interval=interval, start=start, end=end, limit=limit
    )
