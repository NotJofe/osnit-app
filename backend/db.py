import sqlite3, json, threading
from . import config

_lock = threading.Lock()

def init():
    with sqlite3.connect(config.DB_PATH) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS searches (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                module TEXT NOT NULL,
                query TEXT NOT NULL,
                payload TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        conn.commit()

def save_search(module: str, query: str, payload: dict):
    with _lock, sqlite3.connect(config.DB_PATH) as conn:
        conn.execute(
            "INSERT INTO searches (module, query, payload) VALUES (?, ?, ?)",
            (module, query, json.dumps(payload)),
        )
        conn.commit()