from enum import Enum  # noqa: I001
from sqlmodel import Field, SQLModel

# This file contains the model definitions for a Task

class TaskCreate(SQLModel):
    title: str
    done: bool | None = False


class Task(TaskCreate, table=True):
    id: int | None = Field(default=None, primary_key=True)
