import os

from sqlalchemy.engine import URL
from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine
from sqlalchemy.pool.impl import NullPool

from crypto_ingestion_platform.config import Settings

settings = Settings(_env_file=os.getenv("APP_ENV_FILE", ".env"))

url = URL.create(
    drivername="postgresql+asyncpg",
    username=settings.POSTGRES_USER,
    password=settings.POSTGRES_PASSWORD,
    host=settings.DB_HOST,
    port=settings.DB_PORT,
    database=settings.POSTGRES_DB,
)

engine = create_async_engine(url, poolclass=NullPool)

async_session = async_sessionmaker(bind=engine, expire_on_commit=False)


async def get_db():
    async with async_session() as session:
        yield session
