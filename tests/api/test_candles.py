import pytest
from httpx import AsyncClient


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
