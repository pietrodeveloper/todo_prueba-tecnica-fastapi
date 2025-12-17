import pytest

from app.database.models import TaskStatus, User
from app.schemas.task import TaskCreate, TaskUpdate
from app.services import task_service


async def _create_user(session, username: str, email: str) -> User:
    u = User(username=username, email=email, hashed_password="x")
    session.add(u)
    await session.commit()
    await session.refresh(u)
    return u


@pytest.mark.asyncio
async def test_create_task_sets_owner(session):
    user = await _create_user(session, "u1", "u1@example.com")

    payload = TaskCreate(title="t1", description="d1", status="pending")
    task = await task_service.create_task(payload, user, session)

    assert task.id is not None
    assert task.id_user == user.id
    assert task.title == "t1"

@pytest.mark.asyncio
async def test_list_tasks_by_user_filters(session):
    u1 = await _create_user(session, "u1", "u1@example.com")
    u2 = await _create_user(session, "u2", "u2@example.com")

    await task_service.create_task(TaskCreate(title="a", description="a", status="pending"), u1, session)
    await task_service.create_task(TaskCreate(title="b", description="b", status="pending"), u2, session)

    tasks_u1 = await task_service.list_tasks_by_user(u1, session)
    assert len(tasks_u1) == 1
    assert tasks_u1[0].id_user == u1.id

@pytest.mark.asyncio
async def test_get_task_by_id_respects_ownership(session):
    u1 = await _create_user(session, "u1", "u1@example.com")
    u2 = await _create_user(session, "u2", "u2@example.com")

    task = await task_service.create_task(TaskCreate(title="t", description="d", status="pending"), u1, session)

    found = await task_service.get_task_by_id(task.id, u1, session)
    assert found is not None

    not_found = await task_service.get_task_by_id(task.id, u2, session)
    assert not_found is None

@pytest.mark.asyncio
async def test_update_task_updates_fields_and_converts_status(session):
    u1 = await _create_user(session, "u1", "u1@example.com")
    task = await task_service.create_task(TaskCreate(title="t", description="d", status="pending"), u1, session)

    updated = await task_service.update_task(
        task.id,
        TaskUpdate(status="completed", title="t2"),
        u1,
        session,
    )

    assert updated is not None
    assert updated.title == "t2"
    assert updated.status == TaskStatus.COMPLETED

@pytest.mark.asyncio
async def test_delete_task_only_owner_can_delete(session):
    u1 = await _create_user(session, "u1", "u1@example.com")
    u2 = await _create_user(session, "u2", "u2@example.com")

    task = await task_service.create_task(TaskCreate(title="t", description="d", status="pending"), u1, session)

    ok_other = await task_service.delete_task(task.id, u2, session)
    assert ok_other is False

    ok_owner = await task_service.delete_task(task.id, u1, session)
    assert ok_owner is True

    # confirm it's gone
    gone = await task_service.get_task_by_id(task.id, u1, session)
    assert gone is None