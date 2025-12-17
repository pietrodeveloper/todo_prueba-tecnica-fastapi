from datetime import datetime, timezone
from uuid import UUID, uuid4

import pytest
from pydantic import ValidationError

from app.schemas.task import TaskCreate, TaskRead, TaskUpdate


def test_task_read_parses_uuid_and_datetime():
    task_id = uuid4()
    user_id = uuid4()

    data = {
        "id": str(task_id),
        "title": "t1",
        "description": "d1",
        "status": "pending",
        "created_at": datetime.now(timezone.utc).isoformat(),
        "id_user": str(user_id),
    }

    t = TaskRead.model_validate(data)

    assert isinstance(t.id, UUID)
    assert isinstance(t.id_user, UUID)
    assert isinstance(t.created_at, datetime)
    assert t.status == "pending"

def test_task_update_allows_partial_payload():
    u = TaskUpdate.model_validate({})

    assert u.title is None
    assert u.description is None
    assert u.status is None


def test_task_create_rejects_invalid_status():
    with pytest.raises(ValidationError):
        TaskCreate.model_validate({
            "title": "t",
            "description": "d",
            "status": "invalid",
        })