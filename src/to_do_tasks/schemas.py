from datetime import datetime
from enum import Enum

from pydantic import BaseModel, Field


class Priority(str, Enum):
    low = "low"
    medium = "medium"
    high = "high"


class TaskCreateSchema(BaseModel):
    name: str = Field(max_length=21)
    task_description: str
    deadline: datetime | None = None
    completed: bool = False
    priority: Priority = Priority.medium


class TaskReadSchema(TaskCreateSchema):
    id: int = Field(gt=0)
    created_at: datetime
    updated_at: datetime


class TaskUpdateSchema(BaseModel):
    name: str | None = Field(default=None, max_length=21)
    task_description: str | None = None
    deadline: datetime | None = None
    completed: bool | None = None
    priority: Priority | None = None
