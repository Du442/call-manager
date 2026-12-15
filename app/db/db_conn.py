import os
from dotenv import load_dotenv
from sqlmodel.ext.asyncio.session import AsyncSession
from sqlmodel import SQLModel
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker
from sqlalchemy import URL
from typing import AsyncGenerator
from app.model import call

load_dotenv()

path = URL.create(
    drivername=os.getenv("DB_DRIVERNAME"),
    username=os.getenv("DB_USER"),
    password=os.getenv("DB_PWD"),
    port=os.getenv("DB_PORT"),
    database=os.getenv("DB_DATABASE")
)

engine = create_async_engine(
    path,
    echo=False,
)

async_sessionmaker = async_sessionmaker(
    bind=engine,
    class_=AsyncSession,
    expire_on_commit=False,
)

async def init_db() -> None:
    async with engine.begin() as conn:
        await conn.run_sync(SQLModel.metadata.create_all)

async def get_session() -> AsyncGenerator[AsyncSession, None]:
    async with async_sessionmaker() as session:
        yield session