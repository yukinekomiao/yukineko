import sqlite3
from contextlib import closing
from app.config import MYSQL_HOST,MYSQL_DB,MYSQL_PASSWORD,MYSQL_PORT,MYSQL_USER
import pymysql

def connect():
    conn=pymysql.connect(host=MYSQL_HOST, port=MYSQL_PORT,
    user=MYSQL_USER, password=MYSQL_PASSWORD,
    database=MYSQL_DB,
    charset="utf8mb4",
    cursorclass=pymysql.cursors.DictCursor,)
    return conn

def query(sql,params=()):
    with closing(connect()) as conn:
      with closing(conn.cursor()) as cur:
          cur.execute(sql,params)
          return cur.fetchall()

def insert(sql,params=()):
    with closing(connect()) as conn:
        with closing(conn.cursor()) as cur:
            cur.execute(sql,params)
            comment_id = cur.lastrowid
        conn.commit()
    return comment_id

    

     