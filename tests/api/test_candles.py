from fastapi.testclient import TestClient
from crypto_ingestion_platform.main import app
import pytest

def test_candles_missing_parameters():
    client = TestClient(app)
    response = client.get("/api/v1/candles/")
    assert response.status_code == 422

@pytest.mark.parametrize("invalid_date", ["wrong date", "2026-14-01T00:00:00"])
def test_candles_invalid_date(invalid_date):
    client = TestClient(app)
    response = client.get("/api/v1/candles/",
    params={
        "symbol": "BTCUSDT",
        "interval": "1h",
        "start": invalid_date,
        "end": "2026-12-02T00:00:00",
        },
    )
    assert response.status_code == 422

@pytest.mark.parametrize(
    "start, end",
    [
        ("2026-12-20T00:00:00", "2026-12-20T00:00:00"),
        ("2026-12-20T00:00:00", "2026-12-01T00:00:00"),
    ],
)
def test_candles_invalid_date_range(start, end):
    client = TestClient(app)
    response = client.get("/api/v1/candles/",
                          params={
                              "symbol": "BTCUSDT",
                              "interval": "1h",
                              "start": start,
                              "end": end,
                          },
                          )
    assert response.status_code == 422


@pytest.mark.parametrize("invalid_limit", ["limit", 1.5, -1])
def test_candles_invalid_limit(invalid_limit):
    client = TestClient(app)
    response = client.get("/api/v1/candles/",
                          params={
                              "symbol": "BTCUSDT",
                              "interval": "1h",
                              "start": "2026-12-01T00:00:00",
                              "end": "2026-12-02T00:00:00",
                              "limit": invalid_limit,
                          },
                          )
    assert response.status_code == 422