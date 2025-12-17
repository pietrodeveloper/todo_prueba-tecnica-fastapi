from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel.ext.asyncio.session import AsyncSession

from app.core.dependecies import get_current_user
from app.database.models import User
from app.database.session import get_session
from app.schemas.task import TaskCreate, TaskRead, TaskUpdate
from app.services import task_service

router = APIRouter(prefix="/tasks", tags=["tasks"])

@router.post(
    "/",
    response_model=TaskRead,
    status_code=status.HTTP_201_CREATED,
)
async def create_task_endpoint(
    task_create: TaskCreate,
    session: AsyncSession = Depends(get_session),
    current_user: User = Depends(get_current_user),
):
    task = await task_service.create_task(task_create, current_user, session)
    return task

@router.get(
    "/",
    response_model=list[TaskRead],
)
async def list_tasks_endpoint(
    session: AsyncSession = Depends(get_session),
    current_user: User = Depends(get_current_user),
):
    tasks = await task_service.list_tasks_by_user(current_user, session)
    return tasks

@router.get(
    "/{task_id}",
    response_model=TaskRead,
)
async def get_task_endpoint(
    task_id: UUID,
    session: AsyncSession = Depends(get_session),
    current_user: User = Depends(get_current_user),
):
    task = await task_service.get_task_by_id(task_id, current_user, session)
    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")
    return task

@router.put(
    "/{task_id}",
    response_model=TaskRead,
)
async def update_task_endpoint(
    task_id: UUID,
    task_update: TaskUpdate,
    session: AsyncSession = Depends(get_session),
    current_user: User = Depends(get_current_user),
):
    task = await task_service.update_task(task_id, task_update, current_user, session)
    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")
    return task

@router.delete(
    "/{task_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
async def delete_task_endpoint(
    task_id: UUID,
    session: AsyncSession = Depends(get_session),
    current_user: User = Depends(get_current_user),
):
    deleted = await task_service.delete_task(task_id, current_user, session)
    if not deleted:
        raise HTTPException(status_code=404, detail="Task not found")
    return None