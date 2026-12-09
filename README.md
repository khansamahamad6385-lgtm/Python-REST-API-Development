# Task Management REST API — Module 05

**Codomax Digital Solutions | Python Internship | Module 05: Advanced Python Application Development**

A documented REST API built with **FastAPI** and **SQLite**. It demonstrates routing, HTTP methods, database integration, SQL CRUD operations, API-key authentication, request validation, and endpoint testing.

## Features

- Create, view, update, and delete tasks (CRUD).
- SQLite database with automatic table creation.
- REST endpoints using GET, POST, PUT, and DELETE.
- API-key authentication through the `X-API-Key` request header.
- Pydantic schema validation for title, description, and task status.
- Interactive API documentation using Swagger UI.
- Automated tests using Pytest and FastAPI TestClient.

## Project structure

```text
Module_05_Python_REST_API/
├── main.py
├── database.py
├── requirements.txt
├── README.md
├── .env.example
├── .gitignore
└── tests/
    └── test_api.py
```

The `tasks.db` SQLite database is created automatically when the application starts. It is not required to upload a database file.

## Requirements

- Python 3.10 or newer
- pip
- Internet connection for the first-time package installation

## Installation and run

1. Download or clone this repository.
2. Open a terminal in the project folder.
3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Start the API:

   ```bash
   uvicorn main:app --reload
   ```

5. Open `http://127.0.0.1:8000/docs` to use Swagger UI.

## Authentication

Protected task endpoints require this HTTP header:

```text
X-API-Key: codomax-module05-demo-token
```

This is a demonstration token for internship learning. For deployment, set a strong secret using the `API_TOKEN` environment variable and never publish real credentials.

## API endpoint reference

| Method | Endpoint | Purpose | Authentication |
|---|---|---|---|
| GET | `/` | API welcome message | No |
| GET | `/health` | Health check | No |
| POST | `/api/v1/tasks` | Create a task | Yes |
| GET | `/api/v1/tasks` | List all tasks | Yes |
| GET | `/api/v1/tasks/{task_id}` | Get one task | Yes |
| PUT | `/api/v1/tasks/{task_id}` | Update a task | Yes |
| DELETE | `/api/v1/tasks/{task_id}` | Delete a task | Yes |

## Example request body

```json
{
  "title": "Complete Python Module 05",
  "description": "Build and test a REST API",
  "status": "pending"
}
```

Allowed status values: `pending`, `in_progress`, `completed`. The title must contain 3–100 characters. Invalid input returns HTTP `422`.

## Testing

Run:

```bash
pytest -v
```

The test suite checks the health endpoint, authentication, task creation and retrieval, input validation, updating, and deletion.

## Learning outcomes

This project demonstrates:
1. FastAPI framework fundamentals, routing, endpoints, and HTTP request methods.
2. SQLite database setup and SQL-based CRUD operations.
3. Basic API-key authentication and Pydantic schema validation.
4. API testing and automatically generated documentation.

## Note

This project is intended for educational use. The built-in demo API key is not suitable for production. For a real deployment, configure a private secret, use HTTPS, and apply stronger authentication and access controls.
