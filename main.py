"""Todo App - FastAPI + SQLite"""

import sqlite3
from pathlib import Path
from contextlib import asynccontextmanager
from datetime import datetime

from fastapi import FastAPI, Request, Form
from fastapi.responses import RedirectResponse, HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

# Paths
DB_PATH = Path(__file__).parent / "todos.db"
STATIC_DIR = Path(__file__).parent / "static"
TEMPLATES_DIR = Path(__file__).parent / "templates"


# ── Database ──────────────────────────────────────────────────────

def get_db():
    conn = sqlite3.connect(str(DB_PATH))
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_db()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS todos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            completed INTEGER NOT NULL DEFAULT 0,
            created_at TEXT NOT NULL DEFAULT (datetime('now','localtime'))
        )
    """)
    conn.commit()
    conn.close()


def row_to_dict(row):
    """Convert sqlite3.Row to dict for template compatibility."""
    return dict(row)


# ── App Setup ─────────────────────────────────────────────────────

@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    yield


app = FastAPI(title="Todo App", lifespan=lifespan)
templates = Jinja2Templates(directory=str(TEMPLATES_DIR))
app.mount("/static", StaticFiles(directory=str(STATIC_DIR)), name="static")


# ── Routes ────────────────────────────────────────────────────────

@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    conn = get_db()
    rows = conn.execute(
        "SELECT * FROM todos ORDER BY created_at DESC"
    ).fetchall()
    conn.close()
    todos = [row_to_dict(r) for r in rows]
    return templates.TemplateResponse(
        request, "index.html",
        {"todos": todos}
    )


@app.post("/add")
def add(title: str = Form(...)):
    if not title or not title.strip():
        return RedirectResponse("/", status_code=303)
    conn = get_db()
    conn.execute("INSERT INTO todos (title) VALUES (?)", (title.strip(),))
    conn.commit()
    conn.close()
    return RedirectResponse("/", status_code=303)


@app.post("/toggle/{todo_id}")
def toggle(todo_id: int):
    conn = get_db()
    conn.execute(
        "UPDATE todos SET completed = CASE WHEN completed THEN 0 ELSE 1 END WHERE id = ?",
        (todo_id,)
    )
    conn.commit()
    conn.close()
    return RedirectResponse("/", status_code=303)


@app.post("/delete/{todo_id}")
def delete(todo_id: int):
    conn = get_db()
    conn.execute("DELETE FROM todos WHERE id = ?", (todo_id,))
    conn.commit()
    conn.close()
    return RedirectResponse("/", status_code=303)


@app.post("/clear-completed")
def clear_completed():
    conn = get_db()
    conn.execute("DELETE FROM todos WHERE completed = 1")
    conn.commit()
    conn.close()
    return RedirectResponse("/", status_code=303)


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
