from datetime import datetime, timezone
from typing import List

from fastapi import APIRouter, HTTPException

from src.to_do_tasks.schemas import TaskReadSchema, TaskCreateSchema, TaskUpdateSchema

tasks = {}
next_id = 1


router = APIRouter(prefix="/tasks", tags=["Tasks"])

@router.get(
    "/",
    response_model=List[TaskReadSchema],
    summary="Get all tasks",
)
def get_tasks():
    return list(tasks.values())


@router.post(
    "/",
    response_model=TaskReadSchema,
    summary="Create a new task",
)
def create_task(task: TaskCreateSchema):
    global next_id

    task_data = task.model_dump()
    time_now = datetime.now(timezone.utc)
    task_data.update({
        "id": next_id,
        "created_at": time_now,
        "updated_at": time_now,
    })
    tasks[next_id] = task_data

    next_id += 1
    return task_data


@router.put(
    "/{task_id}",
    response_model=TaskReadSchema,
    summary="Update a task",
)
def update_task(task_id: int, update_data: TaskUpdateSchema):
    if task_id not in tasks:
        raise HTTPException(status_code=404, detail="Task not found")

    task = tasks[task_id]
    serialized_data = update_data.model_dump(exclude_unset=True)
    serialized_data.update({"updated_at": datetime.now(timezone.utc)})
    task.update(serialized_data)
    return task

@router.delete(
    "/{task_id}",
    response_model=TaskReadSchema,
    summary="Delete a task",
)
def delete_task(task_id: int):
    if task_id not in tasks:
        raise HTTPException(status_code=404, detail="Task not found")

    return tasks.pop(task_id)
