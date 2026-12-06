from contextlib import asynccontextmanager
from database import *
from typing import Annotated
from sqlmodel import Session, select
from fastapi import FastAPI, Depends, HTTPException, APIRouter
from models import *

router = APIRouter(
    prefix="/tasks",
    tags=["tasks"]
)

SessionDep = Annotated[Session, Depends(getSession)]


# Stage 7 Extras: Simple Random Task
@router.get("/tasks/random/")
def getRandomTask():

    if dummyDatabase is None or len(dummyDatabase) == 0:
        raise HTTPException(404, detail="DB cannot be reached") 

    
    listOfPossibleIds: int = []
    for task in dummyDatabase:
        listOfPossibleIds.append(task.id)

    randomId = random.choice(listOfPossibleIds)
    randomTask = next((s for s in dummyDatabase if randomId == s.id) ,None)

    return randomTask



# Stage 2
@router.get("/tasks")
def getAllTasks(session: SessionDep):
    query = select(Task)
    return session.exec(query).all()


@router.get("/tasks/{id}")
def getTask(id: int, session: SessionDep) -> Task:
    query = select(Task)

    if id is not None:
        query = query.where(Task.id == id)
        return session.exec(query).all()
    else:
        raise HTTPException(status_code=404, detail="Not found")


# Stage 3
@router.post("/tasks", status_code=201)
def addTask(payload: TaskCreate): # Note: Need to create a basemodel if want in JSON Body

    if not payload or payload.title.isspace() or payload.title.strip() == "":
        raise HTTPException(400, detail="Bad Request")

    newId = 1 if len(dummyDatabase) == 0 else (dummyDatabase[-1].id + 1)

    task = Task(id = newId, title = payload.title, done = False)
    dummyDatabase.append(task)
    task = task.model_dump()

    return {"message":"created", **task}


# Stage 4
@router.put("/tasks/{id}")
def updateTask(id: int, payload: TaskUpdate):

    task = next((t for t in dummyDatabase if t.id == id), None)

    if task is None:
        raise HTTPException(404, detail="Unknown ID")

    # Payload Title
    if payload.title is None or payload.title.strip() == "":
        raise HTTPException(400, detail="Bad Request")
    else:
        task.title = payload.title

    # Payload Done
    if payload.title is None or type(payload.done) != bool:
        raise HTTPException(400, detail="Bad Request")
    else:
        task.done = payload.done

    return task


@router.delete("/tasks/{id}", status_code=204)
def deleteTask(id: int):
    task = next((s for s in dummyDatabase if id == s.id) ,None)

    if task is None:
        raise HTTPException(404, detail="Unknown ID")

    dummyDatabase.remove(task)

    # "No Content" — success, nothing to say


