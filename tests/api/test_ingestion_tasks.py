from fastapi.testclient import TestClient
from crypto_ingestion_platform.main import app
import pytest

@pytest.mark.parametrize("invalid_uuid", ["abc", "123", "not-a-uuid"])
def test_get_task_invalid_uuid(invalid_uuid):
    client = TestClient(app)
    response = client.get(
        f"/api/v1/ingestion_tasks/{invalid_uuid}"
    )

    assert response.status_code == 422


@pytest.mark.parametrize("invalid_symbol", ["", None, 123])
def test_create_task_invalid_symbol(invalid_symbol):
    client = TestClient(app)
    response = client.post("/api/v1/ingestion_tasks/",
                           json={
                            "symbol": invalid_symbol,
                            "interval": "1h",
                            "start_time": "2026-12-01T00:00:00Z",
                            "end_time": "2026-12-31T23:59:59Z",
                           },
                        )
    assert response.status_code == 422

@pytest.mark.parametrize("invalid_date", ["2026-12-13:00:00:00", "2026-13-13T00:00:00Z"])
def test_create_task_invalid_date(invalid_date):
    client = TestClient(app)
    response = client.post("/api/v1/ingestion_tasks/",
                           json={
                               "symbol": "BTCUSDT",
                               "interval": "1h",
                               "start_time": invalid_date,
                               "end_time": "2026-12-31T23:59:59Z",
                           },
                           )
    assert response.status_code == 422

@pytest.mark.parametrize(
    "start, end",
    [
        ("2026-12-13T00:00:00Z", "2026-12-01T00:00:00Z"),
        ("2026-12-13T00:00:00Z", "2026-12-13T00:00:00Z"),
    ]
)
def test_create_task_invalid_date_range(start, end):
    client = TestClient(app)
    response = client.post("/api/v1/ingestion_tasks/",
                           json={
                               "symbol": "BTCUSDT",
                               "interval": "1h",
                               "start_time": start,
                               "end_time": end,
                           },
                           )
    assert response.status_code == 422
