import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent / "tasks.db"


def get_connection():
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def init_db():
    with get_connection() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                description TEXT DEFAULT '',
                status TEXT NOT NULL DEFAULT 'pending',
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            )
        """)
        connection.commit()


def row_to_dict(row):
    return dict(row) if row else None


def create_task(title, description, task_status):
    with get_connection() as connection:
        cursor = connection.execute(
            "INSERT INTO tasks (title, description, status) VALUES (?, ?, ?)",
            (title, description, task_status),
        )
        connection.commit()
        return cursor.lastrowid


def get_tasks():
    with get_connection() as connection:
        rows = connection.execute("SELECT * FROM tasks ORDER BY id DESC").fetchall()
        return [dict(row) for row in rows]


def get_task(task_id):
    with get_connection() as connection:
        row = connection.execute(
            "SELECT * FROM tasks WHERE id = ?", (task_id,)
        ).fetchone()
        return row_to_dict(row)


def update_task(task_id, fields):
    allowed_fields = {"title", "description", "status"}
    safe_fields = {key: value for key, value in fields.items() if key in allowed_fields}
    if safe_fields:
        assignments = ", ".join(f"{key} = ?" for key in safe_fields)
        values = list(safe_fields.values()) + [task_id]
        with get_connection() as connection:
            connection.execute(
                f"UPDATE tasks SET {assignments} WHERE id = ?", values
            )
            connection.commit()
    return get_task(task_id)


def delete_task(task_id):
    with get_connection() as connection:
        cursor = connection.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
        connection.commit()
        return cursor.rowcount > 0
