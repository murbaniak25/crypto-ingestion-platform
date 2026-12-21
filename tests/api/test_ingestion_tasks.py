import uuid
from uuid import UUID

import pytest
from httpx import AsyncClient


@pytest.mark.anyio
@pytest.mark.parametrize("invalid_uuid", ["abc", "123", "not-a-uuid"])
async def test_get_task_invalid_uuid(client: AsyncClient, invalid_uuid):
    response = await client.get(f"/api/v1/ingestion_tasks/{invalid_uuid}")

    assert response.status_code == 422


@pytest.mark.anyio
@pytest.mark.parametrize("invalid_symbol", ["", None, 123])
async def test_create_task_invalid_symbol(client: AsyncClient, invalid_symbol):
    response = await client.post(
        "/api/v1/ingestion_tasks/",
        json={
            "symbol": invalid_symbol,
            "interval": "1h",
            "start_time": "2026-12-01T00:00:00Z",
            "end_time": "2026-12-31T23:59:59Z",
        },
    )
    assert response.status_code == 422


@pytest.mark.anyio
@pytest.mark.parametrize(
    "invalid_date", ["2026-12-13:00:00:00", "2026-13-13T00:00:00Z"]
)
async def test_create_task_invalid_date(client: AsyncClient, invalid_date):
    response = await client.post(
        "/api/v1/ingestion_tasks/",
        json={
            "symbol": "BTCUSDT",
            "interval": "1h",
            "start_time": invalid_date,
            "end_time": "2026-12-31T23:59:59Z",
        },
    )
    assert response.status_code == 422


@pytest.mark.anyio
@pytest.mark.parametrize(
    "start, end",
    [
        ("2026-12-13T00:00:00Z", "2026-12-01T00:00:00Z"),
        ("2026-12-13T00:00:00Z", "2026-12-13T00:00:00Z"),
    ],
)
async def test_create_task_invalid_date_range(client: AsyncClient, start, end):
    response = await client.post(
        "/api/v1/ingestion_tasks/",
        json={
            "symbol": "BTCUSDT",
            "interval": "1h",
            "start_time": start,
            "end_time": end,
        },
    )
    assert response.status_code == 422


@pytest.mark.anyio
async def test_create_task_valid_input(client: AsyncClient):
    response = await client.post(
        url="/api/v1/ingestion_tasks/",
        json={
            "symbol": "BTCUSDT",
            "interval": "1h",
            "start_time": "2026-12-13T00:00:00Z",
            "end_time": "2026-12-31T23:59:59Z",
        },
    )
    assert response.status_code == 201

    data = response.json()

    UUID(data["id"])
    assert data["status"] == "pending"
    assert "created_at" in data
    assert data["symbol"] == "BTCUSDT"
    assert data["interval"] == "1h"
    assert data["start_time"] == "2026-12-13T00:00:00Z"
    assert data["end_time"] == "2026-12-31T23:59:59Z"

    task_id = data["id"]

    get_response = await client.get(f"/api/v1/ingestion_tasks/{task_id}")
    assert get_response.status_code == 200
    assert get_response.json()["id"] == task_id
    assert get_response.json()["symbol"] == "BTCUSDT"
    assert get_response.json()["status"] == "pending"


@pytest.mark.anyio
async def test_get_ingestion_task_wrong_id(client: AsyncClient):
    task_id = uuid.uuid4()
    response = await client.get(f"/api/v1/ingestion_tasks/{task_id}")
    assert response.status_code == 404
