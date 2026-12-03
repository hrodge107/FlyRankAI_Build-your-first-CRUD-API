from fastapi import FastAPI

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

