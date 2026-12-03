from fastapi import FastAPI, HTTPException
from scalar_fastapi import get_scalar_api_reference # Stage 5 Equivalent
import random

# Stage 2: In-memomry list of task objects
from models import Task, TaskCreate, TaskUpdate
from database import dummyDatabase

app = FastAPI()


# Stage 7 Extras: Simple Random Task
@app.get("/tasks/random/")
def getRandomTask():

    if dummyDatabase is None or len(dummyDatabase) == 0:
        raise HTTPException(404, detail="DB cannot be reached") 

    
    listOfPossibleIds: int = []
    for task in dummyDatabase:
        listOfPossibleIds.append(task.id)

    randomId = random.choice(listOfPossibleIds)
    randomTask = next((s for s in dummyDatabase if randomId == s.id) ,None)

    return randomTask


# Stage 0
@app.get("/hello", status_code=200)
def helloServer():
    return {"message":"Hello, Server!"}


# Stage 1
@app.get("/")
def describe():
    return { "name": "Task API", "version": "1.0", "endpoints": ["/tasks"] }

@app.get("/health", status_code=200)
def getHealth():
    return {"status":"ok"}


# Stage 2
@app.get("/tasks")
def getAllTasks():
    return dummyDatabase

@app.get("/tasks/{id}")
def getTask(id: int) -> Task:
    task =  next((t for t in dummyDatabase if t.id == id), None)

    if task is None:
        raise HTTPException(404, detail=f"Task {id} not found")

    return task


# Stage 3
@app.post("/tasks", status_code=201)
def addTask(payload: TaskCreate): # Note: Need to create a basemodel if want in JSON Body

    if not payload or payload.title.isspace() or payload.title.strip() == "":
        raise HTTPException(400, detail="Bad Request")

    newId = 1 if len(dummyDatabase) == 0 else (dummyDatabase[-1].id + 1)

    task = Task(id = newId, title = payload.title, done = False)
    dummyDatabase.append(task)
    task = task.model_dump()

    return {"message":"created", **task}


# Stage 4
@app.put("/tasks/{id}")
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


@app.delete("/tasks/{id}", status_code=204)
def deleteTask(id: int):
    task = next((s for s in dummyDatabase if id == s.id) ,None)

    if task is None:
        raise HTTPException(404, detail="Unknown ID")

    dummyDatabase.remove(task)

    # "No Content" — success, nothing to say




# For help in testing
# Stage 5 Equivalent
@app.get("/scalar", include_in_schema=0)
def getScalarDocs():
    return get_scalar_api_reference(
        openapi_url=app.openapi_url,
        title="Scalar API"
    )
