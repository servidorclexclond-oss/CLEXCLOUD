import sqlite3
from datetime import datetime, timezone
from server.config import DB_PATH

def _connect():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    return connection

def initialize_database():
    with _connect() as connection:
        connection.execute(
            "CREATE TABLE IF NOT EXISTS events (id INTEGER PRIMARY KEY AUTOINCREMENT, event TEXT NOT NULL, created_at TEXT NOT NULL)"
        )
        connection.commit()

def add_event(event: str):
    timestamp = datetime.now(timezone.utc).isoformat()
    with _connect() as connection:
        connection.execute(
            "INSERT INTO events (event, created_at) VALUES (?, ?)",
            (event[:200], timestamp),
        )
        connection.commit()

def latest_events(limit: int = 20):
    with _connect() as connection:
        rows = connection.execute(
            "SELECT id, event, created_at FROM events ORDER BY id DESC LIMIT ?",
            (limit,),
        ).fetchall()
    return [dict(row) for row in rows]
