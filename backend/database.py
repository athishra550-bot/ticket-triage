import os, sqlite3
from pathlib import Path

DB_PATH = os.getenv("DATABASE_PATH", str(Path(__file__).with_name("tickets.db")))

def connect():
    db = sqlite3.connect(DB_PATH)
    db.row_factory = sqlite3.Row
    return db

def init_db():
    with connect() as db:
        db.execute("""
        CREATE TABLE IF NOT EXISTS tickets (
          id INTEGER PRIMARY KEY AUTOINCREMENT,
          body TEXT NOT NULL,
          category TEXT NOT NULL,
          priority TEXT NOT NULL,
          sentiment TEXT NOT NULL,
          team TEXT NOT NULL,
          reply TEXT NOT NULL,
          model_mode TEXT NOT NULL,
          created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
        )
        """)

def save_ticket(body, result):
    with connect() as db:
        cur = db.execute(
          """INSERT INTO tickets(body,category,priority,sentiment,team,reply,model_mode)
             VALUES(?,?,?,?,?,?,?)""",
          (body,result.category,result.priority,result.sentiment,result.team,result.reply,result.model_mode)
        )
        return cur.lastrowid

def list_tickets(limit=100):
    with connect() as db:
        return [dict(row) for row in db.execute(
          "SELECT * FROM tickets ORDER BY id DESC LIMIT ?", (limit,)
        ).fetchall()]

def get_analytics():
    with connect() as db:
        rows = db.execute("SELECT category, COUNT(*) AS count FROM tickets GROUP BY category").fetchall()
        priorities = db.execute("SELECT priority, COUNT(*) AS count FROM tickets GROUP BY priority").fetchall()
        return {"by_category":{r["category"]:r["count"] for r in rows},
                "by_priority":{r["priority"]:r["count"] for r in priorities}}
