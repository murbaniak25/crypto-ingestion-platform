from fastapi import FastAPI

from crypto_ingestion_platform.api.v1.routes import router

app = FastAPI()

app.include_router(router)
