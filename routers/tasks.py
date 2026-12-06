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
@router.get("/")
def getAllTasks(session: SessionDep):
    query = select(Task)
    return session.exec(query).all()


@router.get("/{id}")
def getTask(id: int, session: SessionDep) -> Task:
    query = select(Task)

    if id is not None:
        query = query.where(Task.id == id)
        return session.exec(query).all()
    else:
        raise HTTPException(status_code=404, detail="Not found")


# Stage 3
@router.post("/", status_code=201)
def addTask(payload: TaskCreate, session: SessionDep) -> Task: # Note: Need to create a basemodel if want in JSON Body

    if not payload or payload.title.isspace() or payload.title.strip() == "":
        raise HTTPException(400, detail="Bad Request")

    newTask = Task.model_validate(payload)
    session.add(newTask)
    session.commit()
    session.refresh(newTask)

    return {"Message": "Added successfully!", **newTask.model_dump()}

    


# Stage 4
@router.put("/{id}")
def updateTask(id: int, payload: TaskCreate, session: SessionDep):
    originalTask = session.get(Task, id)

    if not originalTask:
        return HTTPException(status_code=404, detail="Not Found")

    newTaskData = payload.model_dump()
    originalTask.sqlmodel_update(newTaskData)

    session.add(originalTask)
    session.commit()
    session.refresh(originalTask)

    return originalTask


@router.delete("/tasks/{id}", status_code=204)
def deleteTask(id: int, session: SessionDep):
    originalTask = session.get(Task, id)

    if not originalTask:
        raise HTTPException(404, detail="Unknown ID")

    session.delete(originalTask)
    session.commit()

    # "No Content" — success, nothing to say


