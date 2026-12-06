from fastapi import APIRouter

from crypto_ingestion_platform.api.v1 import candles, health, ingestion_tasks

router = APIRouter(prefix="/api/v1")

router.include_router(router=health.router, prefix="/health")
router.include_router(router=candles.router, prefix="/candles")
router.include_router(router=ingestion_tasks.router, prefix="/ingestion_tasks")
