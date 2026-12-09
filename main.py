import os
from typing import Optional

from fastapi import FastAPI, Depends, Header, HTTPException, status
from pydantic import BaseModel, Field
from database import init_db, create_task, get_tasks, get_task, update_task, delete_task

API_TOKEN = os.getenv("API_TOKEN", "codomax-module05-demo-token")

app = FastAPI(
    title="Task Management REST API",
    description=(
        "A beginner-friendly REST API built with FastAPI and SQLite. "
        "Protected endpoints require the X-API-Key header."
    ),
    version="1.0.0",
)


@app.on_event("startup")
def startup_event():
    init_db()


class TaskCreate(BaseModel):
    title: str = Field(..., min_length=3, max_length=100, examples=["Complete Module 05"])
    description: Optional[str] = Field(default="", max_length=500)
    status: str = Field(default="pending", pattern="^(pending|in_progress|completed)$")


class TaskUpdate(BaseModel):
    title: Optional[str] = Field(default=None, min_length=3, max_length=100)
    description: Optional[str] = Field(default=None, max_length=500)
    status: Optional[str] = Field(default=None, pattern="^(pending|in_progress|completed)$")


def verify_api_key(x_api_key: str = Header(default="")):
    if x_api_key != API_TOKEN:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or missing API key",
        )


@app.get("/", tags=["General"])
def root():
    """Welcome endpoint and basic API information."""
    return {"message": "Task Management REST API is running", "docs": "/docs"}


@app.get("/health", tags=["General"])
def health():
    """Public health-check endpoint."""
    return {"status": "healthy"}


@app.post("/api/v1/tasks", status_code=status.HTTP_201_CREATED, tags=["Tasks"], dependencies=[Depends(verify_api_key)])
def add_task(task: TaskCreate):
    """Create a task. Requires X-API-Key."""
    task_id = create_task(task.title, task.description or "", task.status)
    return get_task(task_id)


@app.get("/api/v1/tasks", tags=["Tasks"], dependencies=[Depends(verify_api_key)])
def list_tasks():
    """Return all tasks. Requires X-API-Key."""
    return {"count": len(get_tasks()), "tasks": get_tasks()}


@app.get("/api/v1/tasks/{task_id}", tags=["Tasks"], dependencies=[Depends(verify_api_key)])
def read_task(task_id: int):
    """Return one task by ID. Requires X-API-Key."""
    task = get_task(task_id)
    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")
    return task


@app.put("/api/v1/tasks/{task_id}", tags=["Tasks"], dependencies=[Depends(verify_api_key)])
def edit_task(task_id: int, task: TaskUpdate):
    """Update supplied fields of a task. Requires X-API-Key."""
    existing = get_task(task_id)
    if existing is None:
        raise HTTPException(status_code=404, detail="Task not found")
    values = task.model_dump(exclude_unset=True)
    if not values:
        raise HTTPException(status_code=400, detail="No fields provided for update")
    updated = update_task(task_id, values)
    return updated


@app.delete("/api/v1/tasks/{task_id}", tags=["Tasks"], dependencies=[Depends(verify_api_key)])
def remove_task(task_id: int):
    """Delete a task. Requires X-API-Key."""
    if not delete_task(task_id):
        raise HTTPException(status_code=404, detail="Task not found")
    return {"message": "Task deleted successfully", "task_id": task_id}
