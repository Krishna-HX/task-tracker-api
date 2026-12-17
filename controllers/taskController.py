from typing import Optional

from fastapi import HTTPException

from models.taskModel import Task, TaskStatus


tasks: list[Task] = []
next_id = 0


def _find_task(task_id: int) -> Task:
    for task in tasks:
        if task.task_id == task_id:
            return task
    raise HTTPException(status_code=404, detail="Task not found")


def create_task(task: Task):
    global next_id

    next_id += 1
    task.task_id = next_id
    tasks.append(task)

    return {
        "isSuccess": True,
        "message": "Task created successfully",
        "task": task,
    }


def get_tasks(status: Optional[TaskStatus] = None):
    result = tasks if status is None else [t for t in tasks if t.status == status]

    return {
        "isSuccess": True,
        "count": len(result),
        "tasks": result,
    }


def get_task(task_id: int):
    return {
        "isSuccess": True,
        "task": _find_task(task_id),
    }


def update_task_status(task_id: int, new_status: TaskStatus):
    task = _find_task(task_id)
    task.status = new_status
    return {
        "isSuccess": True,
        "message": "Task status updated successfully",
        "task": task,
    }
