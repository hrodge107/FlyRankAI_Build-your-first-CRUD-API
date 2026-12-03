from pydantic import BaseModel

# This file contains the model definitions for a Task

class Task(BaseModel):
    id: int
    title: str
    done: bool