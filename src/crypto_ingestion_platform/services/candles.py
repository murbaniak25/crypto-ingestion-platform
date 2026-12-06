from datetime import datetime

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from crypto_ingestion_platform.db.models.candle import Candle


async def get_candles(
    db: AsyncSession,
    symbol: str,
    interval: str,
    start: datetime,
    end: datetime,
    limit: int = 100,
):
    stmt = (
        select(Candle)
        .where(
            Candle.symbol == symbol,
            Candle.interval == interval,
            Candle.open_time >= start,
            Candle.open_time < end,
        )
        .order_by(Candle.open_time)
        .limit(limit)
    )

    result = await db.execute(stmt)
    candles = result.scalars().all()

    return candles
