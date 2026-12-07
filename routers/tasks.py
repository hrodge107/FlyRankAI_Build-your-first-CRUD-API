import random
from typing import Annotated
from fastapi import APIRouter, Depends, HTTPException

from models import TaskCreate
from repository import TaskRepository, get_task_repository

router = APIRouter(
    prefix="/tasks",
    tags=["tasks"]
)

RepoDep = Annotated[TaskRepository, Depends(get_task_repository)]


@router.get("/tasks/random/", status_code=200)
def getRandomTask(repo: RepoDep):
    tasks = repo.list_all()
    if not tasks:
        raise HTTPException(status_code=404, detail="No tasks found")
    return random.choice(tasks)


@router.get("/")
def getAllTasks(repo: RepoDep):
    return repo.list_all()


@router.get("/{id}")
def getTask(id: int, repo: RepoDep):
    task = repo.get_by_id(id)
    if not task:
        raise HTTPException(status_code=404, detail="Not found")
    return task


@router.post("/", status_code=201)
def addTask(payload: TaskCreate, repo: RepoDep):
    if not payload or payload.title.isspace() or payload.title.strip() == "":
        raise HTTPException(400, detail="Bad Request")
    new_task = repo.create(payload)
    return {"Message": "Added successfully!", **new_task.model_dump()}


@router.put("/{id}")
def updateTask(id: int, payload: TaskCreate, repo: RepoDep):
    updated = repo.update(id, payload)
    if not updated:
        raise HTTPException(status_code=404, detail="Not Found")
    return updated


@router.delete("/tasks/{id}", status_code=204)
def deleteTask(id: int, repo: RepoDep):
    if not repo.delete(id):
        raise HTTPException(404, detail="Unknown ID")