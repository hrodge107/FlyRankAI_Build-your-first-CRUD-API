# Build your first CRUD API
- (2026/12/6) Done with W3 · A2 — Connecting your CRUD to the database
- (2026/12/7) Done with W3 · A3 — PostgreSQL in Docker + Repository Pattern + Docker Compose
- (2026/12/8) Done with W2 · A4 — Auth · Login & protect

## Step 1: Ensure you have Python installed on your device 
https://www.python.org/

## Step 2: Have your own IDE where you can start coding
I used VS Code for this, and install official Python extensions
- Pylance
- Python
- Python Debugger
- Python Environments

## Step 3: Create virtual environment using this command from your project dir
python -m venv ./venv

## Step 4: Create virtual environment and run the commands in sequence, one at a time
venv/scripts/activate

pip install fastapi[all]

pip install scalar_fastapi

pip install sqlmodel # Installs SQLModel and SQLAlchemy

## Step 5: Ensure that the interpreter you used is the `python.exe` at the `\.venv\Scripts`
If you are in VS Code Windows, you can use `CTRL SHIFT + P` and search `Select Python Interpreter`

## Step 6: Run the Program
To run: `fastapi dev main.py`


## PS: No AI tools were used to write code and docs :) 

---

## SQLModel
SQLModel is used to define the `Task` table and query the SQLite database.
- `models.py` — `class Task(TaskCreate, table=True)` makes the class a table, and each field a column.
- `database.py` — `create_engine(sqliteUrl)` connects to `tasks.db`, and `getSession()` opens a `Session(engine)` for each request.
- `main.py` — `createDbAndTables()` creates the tables at startup, then `seedDatabase()` inserts 3 tasks when the database is empty.
- `routers/tasks.py` — `select(Task)` reads tasks, and `session.add()` / `session.commit()` save them.

## SQLModel Query Example
SQLModel was used to simplify database operations in the app, as mentioned in the recording. From `routers/tasks.py` — `getAllTasks()`:

| SQLModel | Equivalent SQL |
| :--- | :--- |
| `session.exec(select(Task)).all()` | `SELECT task.title, task.done, task.id FROM task;` |


## Table Endpoints

| Method | Endpoint | Description | Request Body | Success Status |
| :--- | :--- | :--- | :--- | :--- |
| `GET` | `/` | Returns API name, version, and available endpoints | None | `200 OK` |
| `GET` | `/hello` | Returns a simple server greeting | None | `200 OK` |
| `GET` | `/health` | Health check endpoint | None | `200 OK` |
| `GET` | `/tasks` | Retrieves all tasks | None | `200 OK` |
| `GET` | `/tasks/{id}` | Retrieves a specific task by ID | None | `200 OK` |
| `GET` | `/tasks/random/` | Retrieves a single random task | None | `200 OK` |
| `POST` | `/tasks` | Creates a new task | `{"title": "string"}` | `201 OK` |
| `PUT` | `/tasks/{id}` | Updates an existing task's title and status | `{"title": "string", "done": bool}` | `200 OK` |
| `DELETE` | `/tasks/{id}` | Deletes a task by ID | None | `204 No Content` |
| `GET` | `/scalar` | Interactive Scalar API documentation | None | `200 OK` |


## Curl

01_CRUD> curl.exe -i -X PUT http://127.0.0.1:8000/tasks/1 -H "Accept: application/json" -H "Content-Type: application/json" -d '{""title"": ""Pizza Eating"", ""done"": true}'
HTTP/1.1 200 OK
date: Thu, 03 Dec 2026 12:27:51 GMT
server: uvicorn
content-length: 43
content-type: application/json

{"id":1,"title":"Pizza Eating","done":true}

## Swagger Docs UI
![alt text](image.png)


## DB Screenshot
![alt text](image-1.png)

---

## W3 · A3: PostgreSQL in Docker + Repository Pattern

### Setup & Run (One Command)
1. Make sure **Docker Desktop** is running.
2. Copy `.env.example` to `.env` (already gitignored):
   ```powershell
   Copy-Item .env.example .env
   ```
3. Start PostgreSQL (with persistent `pgdata` volume) + FastAPI together:
   ```powershell
   docker compose up --build -d
   ```
   - `db` runs `postgres:16`, mounts `pgdata:/var/lib/postgresql/data`, and runs `init.sql` on first boot to create the `task` table.
   - `app` builds from `Dockerfile`, waits until `db` passes its `pg_isready` healthcheck, and serves the API on `http://127.0.0.1:8000`.

### Repository Layer (Swapping Storage)
- `repository.py` defines `TaskRepository` (interface), `InMemoryTaskRepository`, and `PostgresTaskRepository`.
- `PostgresTaskRepository` replaced the previous direct storage usage, and `get_task_repository()` in `repository.py` is the single swap point.
- `routers/tasks.py` depends only on `TaskRepository` (`RepoDep`), so the routes and service behavior stay unchanged when swapping storage.

### Persistence Proof (Across Container Restart)
1. Create a new task:
   ```powershell
   01_CRUD> curl.exe -s -X POST http://127.0.0.1:8000/tasks/ -H "Content-Type: application/json" -d '{\"title\": \"Survived container restart\", \"done\": false}'
   {"Message":"Added successfully!","id":4,"title":"Survived container restart","done":false}
   ```
2. Tear down containers (without `-v` so the `pgdata` volume is preserved) and start again:
   ```powershell
   01_CRUD> docker compose down
   01_CRUD> docker compose up -d
   ```
3. Verify the row survived the restart:
   ```powershell
   01_CRUD> curl.exe -s http://127.0.0.1:8000/tasks/
   [{"id":1,"title":"Do one jump","done":false},{"id":2,"title":"Do two walks around the park","done":false},{"id":3,"title":"Say Hi three times","done":false},{"id":4,"title":"Survived container restart","done":false}]
   ```

## A4 API reference

| Method | Endpoint | Auth | Success |
| --- | --- | --- | --- |
| POST | /auth/signup | none | 201 |
| POST | /auth/login | none | 200 |
| POST | /auth/logout | Bearer | 204 |
| GET | /protected/profile | Bearer | 200 |
| GET | /public/info | none | 200 |

Setup: copy `.env.example` to `.env`, fill in your Supabase URL + anon key.
Run: `fastapi dev main.py` → http://127.0.0.1:8000/docs

![Swagger with bearer auth](swagger-auth.png)
