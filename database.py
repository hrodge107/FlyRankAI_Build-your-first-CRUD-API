import os
from dotenv import load_dotenv
from sqlmodel import SQLModel, create_engine, Session, select

from models import Task

load_dotenv()  # Loads variables from .env

DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///tasks.db")

# SQLite needs check_same_thread=False; Postgres does not allow it
connect_args = {"check_same_thread": False} if DATABASE_URL.startswith("sqlite") else {}

engine = create_engine(DATABASE_URL, echo=True, connect_args=connect_args)


def createDbAndTables():
    SQLModel.metadata.create_all(engine)


def seedDatabase():
    with Session(engine) as session:
        if session.exec(select(Task)).first():
            return
        session.add_all([
            Task(title="Do one jump"),
            Task(title="Do two walks around the park"),
            Task(title="Say Hi three times"),
        ])
        session.commit()


def getSession():
    with Session(engine) as session:
        yield session