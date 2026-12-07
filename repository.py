from typing import Protocol
from fastapi import Depends
from sqlmodel import Session, select

from database import getSession
from models import Task, TaskCreate


# 1. The shared "menu" of actions every storage must support
class TaskRepository(Protocol):
    def list_all(self) -> list[Task]: ...
    def get_by_id(self, task_id: int) -> Task | None: ...
    def create(self, payload: TaskCreate) -> Task: ...
    def update(self, task_id: int, payload: TaskCreate) -> Task | None: ...
    def delete(self, task_id: int) -> bool: ...


# 2. Option A: In-memory storage (a plain Python dict, resets on restart)
class InMemoryTaskRepository:
    def __init__(self) -> None:
        self._store: dict[int, Task] = {}
        self._next_id = 1

    def list_all(self) -> list[Task]:
        return list(self._store.values())

    def get_by_id(self, task_id: int) -> Task | None:
        return self._store.get(task_id)

    def create(self, payload: TaskCreate) -> Task:
        task = Task(id=self._next_id, title=payload.title, done=payload.done)
        self._store[self._next_id] = task
        self._next_id += 1
        return task

    def update(self, task_id: int, payload: TaskCreate) -> Task | None:
        task = self._store.get(task_id)
        if not task:
            return None
        task.title = payload.title
        task.done = payload.done
        return task

    def delete(self, task_id: int) -> bool:
        return self._store.pop(task_id, None) is not None


# 3. Option B: Postgres storage (saves permanently in PostgreSQL)
class PostgresTaskRepository:
    def __init__(self, session: Session) -> None:
        self.session = session

    def list_all(self) -> list[Task]:
        return list(self.session.exec(select(Task)).all())

    def get_by_id(self, task_id: int) -> Task | None:
        return self.session.get(Task, task_id)

    def create(self, payload: TaskCreate) -> Task:
        new_task = Task.model_validate(payload)
        self.session.add(new_task)
        self.session.commit()
        self.session.refresh(new_task)
        return new_task

    def update(self, task_id: int, payload: TaskCreate) -> Task | None:
        original = self.session.get(Task, task_id)
        if not original:
            return None
        original.sqlmodel_update(payload.model_dump())
        self.session.add(original)
        self.session.commit()
        self.session.refresh(original)
        return original

    def delete(self, task_id: int) -> bool:
        original = self.session.get(Task, task_id)
        if not original:
            return False
        self.session.delete(original)
        self.session.commit()
        return True


# 4. SWAP STORAGE HERE (change this 1 line to switch between InMemory and Postgres)
def get_task_repository(session: Session = Depends(getSession)) -> TaskRepository:
    return PostgresTaskRepository(session)