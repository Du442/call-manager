from fastapi import FastAPI
from app.api.v1.router import api_router
from contextlib import asynccontextmanager
from app.db.db_conn import init_db

@asynccontextmanager
async def lifespan(app: FastAPI):
    await init_db()
    yield

app = FastAPI(
    title="Call manager",
    description="API Manager to create, update and close calls.",
    version="v1",
    lifespan=lifespan
)

app.include_router(api_router)

app.get("/health")
def health_check():
    return {"status": "OK"}