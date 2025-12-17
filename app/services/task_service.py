
from typing import List, Optional
from uuid import UUID

from sqlmodel import select
from sqlmodel.ext.asyncio.session import AsyncSession

from app.database.models import Task, TaskStatus, User
from app.schemas.task import TaskCreate, TaskUpdate


# -----------------------
# Create
# -----------------------
async def create_task(
    task_create: TaskCreate,
    user: User,
    session: AsyncSession,
) -> Task:
    task = Task(
        **task_create.model_dump(),
        id_user=user.id,
    )

    session.add(task)
    await session.commit()
    await session.refresh(task)
    return task

# -----------------------
# Read
# -----------------------
async def list_tasks_by_user(
    user: User,
    session: AsyncSession,
) -> List[Task]:
    result = await session.exec(
        select(Task).where(Task.id_user == user.id)
    )
    return list(result.all())


async def get_task_by_id(
    task_id: UUID,
    user: User,
    session: AsyncSession,
) -> Optional[Task]:
    result = await session.exec(
        select(Task).where(
            Task.id == task_id,
            Task.id_user == user.id,
        )
    )
    return result.first()

# -----------------------
# Update
# -----------------------
async def update_task(
    task_id: UUID,
    task_update: TaskUpdate,
    user: User,
    session: AsyncSession,
) -> Optional[Task]:
    task = await get_task_by_id(task_id, user, session)
    if task is None:
        return None

    update_data = task_update.model_dump(exclude_unset=True)

    if "status" in update_data:
        update_data["status"] = TaskStatus(update_data["status"])

    for field, value in update_data.items():
        setattr(task, field, value)

    session.add(task)
    await session.commit()
    await session.refresh(task)
    return task


# -----------------------
# Delete
# -----------------------
async def delete_task(
    task_id: UUID,
    user: User,
    session: AsyncSession,
) -> bool:
    task = await get_task_by_id(task_id, user, session)
    if task is None:
        return False

    await session.delete(task)
    await session.commit()
    return True