from fastapi import FastAPI, HTTPException
from scalar_fastapi import get_scalar_api_reference


# Stage 2: In-memomry list of task objects
from models import Task, TaskCreate
from database import dummyDatabase

app = FastAPI()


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
@app.post("/tasks")
def addTask(payload: TaskCreate): # Note: Need to create a basemodel if want in JSON Body

    if not payload or payload.title.isspace() or payload.title.strip() == "":
        raise HTTPException(400, detail="Bad Request")

    newId = 1 if len(dummyDatabase) == 0 else (dummyDatabase[-1].id + 1)
    task = Task(id = newId, title = payload.title, done = False)
    dummyDatabase.append(task)
    task = task.model_dump()
    return {"message":"created", **task}




# For help in testing
@app.get("/scalar", include_in_schema=0)
def getScalarDocs():
    return get_scalar_api_reference(
        openapi_url=app.openapi_url,
        title="Scalar API"
    )
