from sqlmodel import SQLModel, create_engine, Session  # noqa: I001

sqliteFileName = "tasks.db"
sqliteUrl = f"sqlite:///{sqliteFileName}"

engine = create_engine(sqliteUrl, 
                       echo=True, 
                       connect_args={"check_same_thread": False})

def createDbAndTables():
    SQLModel.metadata.create_all(engine)


def getSession():
    with Session(engine) as session:
        yield session
