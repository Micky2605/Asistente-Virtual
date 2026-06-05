import sqlite3
import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

_DB_PATH = os.getenv("DATABASE_URL", "backend/database/problems.db")


def get_connection() -> sqlite3.Connection:
    Path(_DB_PATH).parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(_DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db() -> None:
    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS problems (
                id          INTEGER PRIMARY KEY AUTOINCREMENT,
                title       TEXT NOT NULL,
                description TEXT,
                level       TEXT CHECK(level IN ('facil','medio','dificil')),
                source      TEXT,
                link        TEXT,
                hints       TEXT,
                created_at  DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        """)
        conn.commit()
