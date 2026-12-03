from fastapi import FastAPI

app = FastAPI()


# Stage 0
@app.get("/", status_code=200)
def helloServer():
    return {"message":"Hello, Server!"}
