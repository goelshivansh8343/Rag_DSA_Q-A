import sqlite3
from datetime import datetime

def log_query(question, answer):

    conn = sqlite3.connect("logs/history.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            question TEXT,
            answer TEXT,
            timestamp TEXT
        )
    """)

    cursor.execute("""
        INSERT INTO logs (question, answer, timestamp)
        VALUES (?, ?, ?)
    """, (question, answer, datetime.now().isoformat()))

    conn.commit()
    conn.close()