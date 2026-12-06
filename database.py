from sqlmodel import SQLModel, create_engine, Session, select  # noqa: I001

from models import Task

sqliteFileName = "tasks.db"
sqliteUrl = f"sqlite:///{sqliteFileName}"

engine = create_engine(sqliteUrl, 
                       echo=True, 
                       connect_args={"check_same_thread": False})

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
