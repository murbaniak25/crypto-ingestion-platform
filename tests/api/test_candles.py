from datetime import UTC, datetime

import pytest
from httpx import AsyncClient
from sqlalchemy.ext.asyncio import AsyncSession

from crypto_ingestion_platform.db.models import Candle


@pytest.mark.anyio
async def test_candles_missing_parameters(client: AsyncClient):
    response = await client.get("/api/v1/candles/")
    assert response.status_code == 422


@pytest.mark.anyio
@pytest.mark.parametrize("invalid_date", ["wrong date", "2026-14-01T00:00:00"])
async def test_candles_invalid_date(client: AsyncClient, invalid_date):
    response = await client.get(
        "/api/v1/candles/",
        params={
            "symbol": "BTCUSDT",
            "interval": "1h",
            "start": invalid_date,
            "end": "2026-12-02T00:00:00",
        },
    )
    assert response.status_code == 422


@pytest.mark.anyio
@pytest.mark.parametrize(
    "start, end",
    [
        ("2026-12-20T00:00:00", "2026-12-20T00:00:00"),
        ("2026-12-20T00:00:00", "2026-12-01T00:00:00"),
    ],
)
async def test_candles_invalid_date_range(client: AsyncClient, start, end):
    response = await client.get(
        "/api/v1/candles/",
        params={
            "symbol": "BTCUSDT",
            "interval": "1h",
            "start": start,
            "end": end,
        },
    )
    assert response.status_code == 422


@pytest.mark.anyio
@pytest.mark.parametrize("invalid_limit", ["limit", 1.5, -1])
async def test_candles_invalid_limit(client: AsyncClient, invalid_limit):
    response = await client.get(
        "/api/v1/candles/",
        params={
            "symbol": "BTCUSDT",
            "interval": "1h",
            "start": "2026-12-01T00:00:00",
            "end": "2026-12-02T00:00:00",
            "limit": invalid_limit,
        },
    )
    assert response.status_code == 422


@pytest.mark.anyio
async def test_get_candles_returns_empty_list(client: AsyncClient):
    response = await client.get(
        "/api/v1/candles/",
        params={
            "symbol": "BTCUSDT",
            "interval": "1h",
            "start": "2026-12-01T00:00:00Z",
            "end": "2026-12-02T00:00:00Z",
        },
    )
    assert response.status_code == 200
    assert response.json() == []


@pytest.mark.anyio
async def test_get_candles_returns_candles(
    client: AsyncClient, db_session: AsyncSession
):
    c1 = Candle(
        symbol="BTCUSDT",
        interval="1h",
        open_time=datetime(2026, 12, 21, tzinfo=UTC),
        open=10.0,
        high=20.0,
        low=5.0,
        close=15.0,
        volume=125.5,
    )
    c2 = Candle(
        symbol="BTCUSDT",
        interval="1h",
        open_time=datetime(2026, 12, 22, tzinfo=UTC),
        open=95000,
        high=96000,
        low=94500,
        close=95500,
        volume=100,
    )

    c3 = Candle(
        symbol="ETHUSDT",
        interval="1h",
        open_time=datetime(2026, 12, 22, tzinfo=UTC),
        open=95000,
        high=96000,
        low=94500,
        close=95500,
        volume=100,
    )
    db_session.add_all([c2, c1, c3])
    await db_session.flush()

    response = await client.get(
        "/api/v1/candles/",
        params={
            "symbol": "BTCUSDT",
            "interval": "1h",
            "start": "2026-12-21T00:00:00Z",
            "end": "2026-12-23T00:00:00Z",
        },
    )
    assert response.status_code == 200
    data = response.json()
    assert data[0]["symbol"] == "BTCUSDT"
    assert data[0]["interval"] == "1h"
    assert len(data) == 2

    assert data[0]["open_time"] == "2026-12-21T00:00:00Z"
    assert data[1]["open_time"] == "2026-12-22T00:00:00Z"

    assert float(data[0]["close"]) == 15.0
    assert float(data[1]["close"]) == 95500.0

    response = await client.get(
        "/api/v1/candles/",
        params={
            "symbol": "BTCUSDT",
            "interval": "1h",
            "start": "2026-12-21T00:00:00Z",
            "end": "2026-12-23T00:00:00Z",
            "limit": 1,
        },
    )
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 1
    assert data[0]["open_time"] == "2026-12-21T00:00:00Z"
