import pytest

from app.core.dependecies import get_current_user
from app.database.models import User
from app.main import app


@pytest.mark.asyncio
async def test_tasks_requires_auth(client):
    r = await client.get("/api/tasks/")
    assert r.status_code == 401

@pytest.mark.asyncio
async def test_create_and_list_tasks_ok(client, session):
    user = User(username="u1", email="u1@example.com", hashed_password="x")
    session.add(user)
    await session.commit()
    await session.refresh(user)

    async def override_current_user():
        return user

    app.dependency_overrides[get_current_user] = override_current_user

    payload = {"title": "t1", "description": "d1", "status": "pending"}

    r_create = await client.post("/api/tasks/", json=payload)
    assert r_create.status_code == 201
    created = r_create.json()
    assert created["id_user"] == str(user.id)
    assert created["title"] == "t1"

    r_list = await client.get("/api/tasks/")
    assert r_list.status_code == 200
    data = r_list.json()
    assert len(data) == 1
    assert data[0]["id_user"] == str(user.id)

@pytest.mark.asyncio
async def test_get_task_of_other_user_returns_404(client, session):
    u1 = User(username="u1", email="u1@example.com", hashed_password="x")
    u2 = User(username="u2", email="u2@example.com", hashed_password="x")
    session.add(u1)
    session.add(u2)
    await session.commit()
    await session.refresh(u1)
    await session.refresh(u2)

    # override user = u1
    async def as_u1():
        return u1

    app.dependency_overrides[get_current_user] = as_u1

    payload = {"title": "t1", "description": "d1", "status": "pending"}
    r_create = await client.post("/api/tasks/", json=payload)
    assert r_create.status_code == 201
    task_id = r_create.json()["id"]

    # switch to u2
    async def as_u2():
        return u2

    app.dependency_overrides[get_current_user] = as_u2

    r_get = await client.get(f"/api/tasks/{task_id}")
    assert r_get.status_code == 404