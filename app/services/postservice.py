import app.db.sqlite as sl
import sqlite3
from openai import OpenAI
from app.config import DEEPSEEK_KEY
client = OpenAI(api_key=DEEPSEEK_KEY, base_url="https://api.deepseek.com/v1")
def findPostIndex():
    sql="""select p.id,p.title,p.content,p.user_id,p.created_at,u.username
            from posts p
            join user u on p.user_id = u.id
            order by p.created_at desc
            limit 10"""
    return sl.query(sql,())


def findPostContentById(post_id):
    sql="""select p.id,p.title,p.content,p.created_at,u.username
            from posts p
            join user u on p.user_id=u.id
            where p.id=?"""
    rows=sl.query(sql,(post_id,))
    return rows[0] if rows else None


def addPostService(user_id,title,content):
    sql="""Insert into posts (user_id,title,content) values(?,?,?)"""
    return sl.insert(sql,(user_id,title,content)) 

def summarize_post(post_id)-> str | None:
    post = findPostContentById(post_id)
    if post is None:
        return None
    prompt = f"把下面这帖子总结成三句话:\n{post['title']}\n正文:{post['content']}"
    resp = client.chat.completions.create(
    model="deepseek-chat",
    messages=[
        {"role":"system","content":"尽量简短"},
        {"role":"user","content":prompt}
        ],
    )
    return resp.choices[0].message.content
    