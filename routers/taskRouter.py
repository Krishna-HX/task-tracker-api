from typing import Optional

from fastapi import APIRouter

from controllers import taskController
from models.taskModel import Task, TaskStatus, TaskStatusUpdate

router = APIRouter(prefix="/tasks", tags=["Tasks"])


@router.post("", status_code=201)
def create_task(task: Task):
    return taskController.create_task(task)


@router.get("")
def get_tasks(status: Optional[TaskStatus] = None):
    """List all tasks. Optionally filter with ?status=pending|in_progress|completed"""
    return taskController.get_tasks(status)


@router.get("/{task_id}")
def get_task(task_id: int):
    return taskController.get_task(task_id)


@router.patch("/{task_id}/status")
def update_task_status(task_id: int, body: TaskStatusUpdate):
    return taskController.update_task_status(task_id, body.status)
