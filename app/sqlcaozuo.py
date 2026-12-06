import sqlite3
from app.config import data_db
import secrets
conn=sqlite3.connect(data_db)
conn.execute("DROP TABLE IF EXISTS posts")
conn.execute("""CREATE TABLE IF NOT EXISTS posts(
                  id INTEGER PRIMARY KEY AUTOINCREMENT,
                  user_id INTEGER NOT NULL,
                  title TEXT NOT NULL,
                  content TEXT NOT NULL,
                  created_at TEXT NOT NULL DEFAULT(datetime('now')),
                  FOREIGN KEY (user_id) REFERENCES user(id)
)""")
conn.commit()
conn.close()
