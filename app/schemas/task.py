
from datetime import datetime
from uuid import UUID

from pydantic import BaseModel

from app.database.models import TaskStatus


class TaskBase(BaseModel):
    title: str
    description: str
    status: TaskStatus

class TaskCreate(TaskBase):
    pass

class TaskRead(TaskBase):
    id: UUID
    created_at: datetime
    id_user: UUID

class TaskUpdate(BaseModel):
    title: str | None = None
    description: str | None = None
    status: TaskStatus | None = None