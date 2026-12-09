import os
from pathlib import Path
import pytest
from fastapi.testclient import TestClient

# Use a separate temporary SQLite database for tests.
import database
database.DB_PATH = Path(__file__).parent / "test_tasks.db"

from main import app, API_TOKEN

client = TestClient(app)
HEADERS = {"X-API-Key": API_TOKEN}


@pytest.fixture(autouse=True)
def reset_database():
    if database.DB_PATH.exists():
        database.DB_PATH.unlink()
    database.init_db()
    yield
    if database.DB_PATH.exists():
        database.DB_PATH.unlink()


def test_health_endpoint():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_create_task_requires_api_key():
    response = client.post("/api/v1/tasks", json={"title": "Study Python"})
    assert response.status_code == 401


def test_create_and_get_task():
    created = client.post(
        "/api/v1/tasks",
        headers=HEADERS,
        json={"title": "Study Python", "description": "Practice FastAPI"},
    )
    assert created.status_code == 201
    task_id = created.json()["id"]

    fetched = client.get(f"/api/v1/tasks/{task_id}", headers=HEADERS)
    assert fetched.status_code == 200
    assert fetched.json()["title"] == "Study Python"


def test_validation_rejects_short_title():
    response = client.post(
        "/api/v1/tasks", headers=HEADERS, json={"title": "Hi"}
    )
    assert response.status_code == 422


def test_update_and_delete_task():
    created = client.post(
        "/api/v1/tasks", headers=HEADERS, json={"title": "Original task"}
    )
    task_id = created.json()["id"]

    updated = client.put(
        f"/api/v1/tasks/{task_id}",
        headers=HEADERS,
        json={"status": "completed"},
    )
    assert updated.status_code == 200
    assert updated.json()["status"] == "completed"

    deleted = client.delete(f"/api/v1/tasks/{task_id}", headers=HEADERS)
    assert deleted.status_code == 200

    missing = client.get(f"/api/v1/tasks/{task_id}", headers=HEADERS)
    assert missing.status_code == 404
