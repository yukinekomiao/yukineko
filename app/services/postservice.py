import app.db.sqlite as sl
import sqlite3
import app.agent as ag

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
    
    return ag.run(f"帮我总结id是{post_id}的帖子")
    
    
    
    