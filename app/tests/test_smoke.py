import os

import pytest
from sqlmodel import SQLModel


def test_env_loaded():
    assert "TEST_DATABASE_URL" in os.environ
    assert os.environ["TEST_DATABASE_URL"].startswith("postgresql+asyncpg://")

def test_metadata_has_tables():
    tables = SQLModel.metadata.tables.keys()
    assert "user" in tables
    assert "task" in tables

@pytest.mark.asyncio
async def test_health(client):
    r = await client.get("/health")
    assert r.status_code == 200
    assert r.json()["status"] == "ok"