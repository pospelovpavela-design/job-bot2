 import sqlite3

DB_NAME = "jobs.db"

def init_db():
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    cur.execute("""
    CREATE TABLE IF NOT EXISTS jobs (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        channel TEXT,
        message_id INTEGER,
        text TEXT,
        date TEXT
    )
    """)
    conn.commit()
    conn.close()

def add_job(channel, message_id, text, date):
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    cur.execute("INSERT INTO jobs (channel, message_id, text, date) VALUES (?,?,?,?)",
                (channel, message_id, text, date))
    conn.commit()
    conn.close()

def job_exists(channel, message_id):
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    cur.execute("SELECT 1 FROM jobs WHERE channel=? AND message_id=?", (channel, message_id))
    exists = cur.fetchone()
    conn.close()
    return exists is not None