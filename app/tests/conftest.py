import os

import httpx
import pytest_asyncio
from dotenv import load_dotenv
from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine
from sqlalchemy.pool import NullPool
from sqlmodel import SQLModel
from sqlmodel.ext.asyncio.session import AsyncSession

from app.database.session import get_session
from app.main import app

load_dotenv(".env.test")

engine = create_async_engine(
    os.environ["TEST_DATABASE_URL"],
    echo=False,
    poolclass=NullPool,
)
SessionTest = async_sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)

@pytest_asyncio.fixture(autouse=True)
async def setup_db():
    async with engine.begin() as conn:
        await conn.run_sync(SQLModel.metadata.create_all)
    yield
    async with engine.begin() as conn:
        await conn.run_sync(SQLModel.metadata.drop_all)
    await engine.dispose()

@pytest_asyncio.fixture
async def session():
    async with SessionTest() as s:
        yield s

@pytest_asyncio.fixture
async def client():
    async def override():
        async with SessionTest() as s:
            yield s

    app.dependency_overrides[get_session] = override

    transport = httpx.ASGITransport(app=app)
    async with httpx.AsyncClient(transport=transport, base_url="http://test") as c:
        yield c

    app.dependency_overrides.clear()