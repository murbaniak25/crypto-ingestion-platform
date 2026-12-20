import os

import pytest
from httpx import ASGITransport, AsyncClient
from sqlalchemy.ext.asyncio import AsyncSession

from crypto_ingestion_platform.db.session import engine, get_db
from crypto_ingestion_platform.main import app


@pytest.fixture
def anyio_backend():
    return "asyncio"


@pytest.fixture
async def db_session():
    assert os.getenv("APP_ENV_FILE") == ".env.test"
    assert engine.url.database.endswith("_test")

    async with engine.connect() as connection:
        transaction = await connection.begin()

        async with AsyncSession(
            bind=connection,
            expire_on_commit=False,
            join_transaction_mode="create_savepoint",
        ) as session:
            try:
                yield session
            finally:
                await transaction.rollback()


@pytest.fixture
async def client(db_session):
    async def get_db_test():
        yield db_session

    app.dependency_overrides[get_db] = get_db_test

    try:
        async with AsyncClient(
            transport=ASGITransport(app=app),
            base_url="http://test",
        ) as test_client:
            yield test_client
    finally:
        app.dependency_overrides.pop(get_db, None)
