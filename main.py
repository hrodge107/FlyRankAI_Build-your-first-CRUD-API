from contextlib import asynccontextmanager
from database import *
from typing import Annotated
from sqlmodel import Session, select
from fastapi import FastAPI, Depends, HTTPException, Request
from models import *
from scalar_fastapi import get_scalar_api_reference

from fastapi import FastAPI, Depends, HTTPException, Request
from fastapi.responses import JSONResponse

from auth_errors import AuthError
from routers import auth, tasks, protected   # was: from routers import tasks


@asynccontextmanager
async def lifespan(app: FastAPI):
    createDbAndTables()
    seedDatabase()
    yield

app = FastAPI(lifespan=lifespan)
app.include_router(tasks.router)
app.include_router(auth.router)
app.include_router(protected.router)


@app.exception_handler(AuthError)
async def authErrorHandler(request: Request, exc: AuthError):
    return JSONResponse(status_code=exc.status_code, content={"error": exc.message})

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

# For help in testing
# Stage 5 Equivalent
@app.get("/scalar", include_in_schema=0)
def getScalarDocs():
    return get_scalar_api_reference(
        openapi_url=app.openapi_url,
        title="Scalar API"
    )
