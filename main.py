from fastapi import FastAPI, HTTPException


# Stage 2: In-memomry list of task objects
from models import Task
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


