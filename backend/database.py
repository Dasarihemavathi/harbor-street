import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent.parent / "messages.db"
def get_connection():
    conn=sqlite3.connect(DB_PATH)
    conn.row_factory=sqlite3.Row
    return conn

def init_db():
    conn = get_connection()
    try:
        with conn:
            conn.execute(
                """ CREATE TABLE IF NOT EXISTS messages (
                    id INTEGER PRIMARY KEY AUTOINCREMENT, 
                    name TEXT NOT NULL,
                    email TEXT NOT NULL ,
                    message TEXT NOT NULL,
                    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
                    )"""
            )
            
    finally:
        conn.close()
        
        
def save_message(name, email, message):
    conn = get_connection()
    try:
        with conn:
            conn.execute(
                "INSERT INTO messages (name, email, message) VALUES (?,?,?)",
                (name, email, message)
            )
    finally:
        conn.close()
        
def list_messages():
    conn = get_connection()
    try:
        rows = conn.execute(
            "SELECT id, name, email, message, created_at FROM messages ORDER BY id DESC"
        ).fetchall()
        return [dict(r) for r in rows]
    finally:
        conn.close()
        