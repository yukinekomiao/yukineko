import sqlite3
from app.config import data_db
conn=sqlite3.connect(data_db)
conn.execute("""CREATE TABLE IF NOT EXISTS user(
                  id INTEGER PRIMARY KEY AUTOINCREMENT,
                  username TEXT NOT NULL UNIQUE,
                  password_hash TEXT NOT NULL,
                  role TEXT NOT NULL DEFAULT 'user',
                  created_at TEXT NOT NULL DEFAULT(datetime('now'))
)""")
conn.commit()
conn.close()