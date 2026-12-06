import sqlite3
from contextlib import closing
from app.config import data_db

def connect():
    conn=sqlite3.connect(data_db)
    conn.row_factory = sqlite3.Row
    return conn

def query(sql,params=()):
    with closing(connect()) as conn:
      rows = conn.execute(sql,params).fetchall()
    return [dict(row) for row in rows]

def insert(sql,params=()):
    try:
        with closing(connect()) as conn:
           conn.execute(sql,params)
           conn.commit()
        return True
    except sqlite3.IntegrityError:
        return False
    

     