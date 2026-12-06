# Build your first CRUD API
## Note: (2026/12/6) Done with W3 · A2 — Connecting your CRUD to the database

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


