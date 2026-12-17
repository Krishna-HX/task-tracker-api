from typing import Literal, Optional

from pydantic import BaseModel

TaskStatus = Literal["pending", "in_progress", "completed"]


class Task(BaseModel):
    task_id: Optional[int] = None
    title: str
    description: str
    status: TaskStatus = "pending"


class TaskStatusUpdate(BaseModel):
    status: TaskStatus
