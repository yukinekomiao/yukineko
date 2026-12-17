import app.db.sqlite as sl
import sqlite3
import app.agent as ag
from uuid import uuid4
from pathlib import Path
from app.config import pic_path
def findPostIndex(page: int,keyword,size: int=10):
    offset = (page-1)*size
    sql="""select p.id,p.title,p.content,p.user_id,p.created_at,u.username
            from posts p
            join `user` u on p.user_id = u.id
            where p.title like %s or p.content like %s
            order by p.created_at desc,p.id desc
            limit %s offset %s"""
    return sl.query(sql,(f"%{keyword}%",f"%{keyword}%",size,offset))


def findPostContentById(post_id):
    sql="""select p.id,p.title,p.content,p.created_at,u.username,p.img_name
            from posts p
            join user u on p.user_id=u.id
            where p.id=%s"""
    rows=sl.query(sql,(post_id,))
    return rows[0] if rows else None

def findPostComment_by_postId(post_id):
    sql = """select c.id,c.post_id,c.content,u.username,c.user_id,c.parent_id,c.created_at 
           from comments c
           join user u on u.id=c.user_id 
           where c.post_id=%s
           order by c.created_at asc,c.id desc"""
    return sl.query(sql,(post_id,))
     
def add_comment(post_id,user_id,content,parent_id):
    sql = """insert into comments (post_id,user_id,content,parent_id)
             values(%s,%s,%s,%s)"""
    return sl.insert(sql,(post_id,user_id,content,parent_id))

# def find_comment_by_id(comment_id):
#     sql = """select c.id,u.username,c.content,c.created_at
#              from comments c
#              join user u on c.user_id=u.id
#              where c.id=?"""
#     return sl.query(sql,(comment_id,))

def addPostService(user_id,title,content,img_name=None):
    img_name = img_name or None
    sql="""Insert into posts (user_id,title,content,img_name) values(%s,%s,%s,%s)"""
    return sl.insert(sql,(user_id,title,content,img_name)) 

def summarize_post(post_id)-> str | None:
    return ag.run(f"帮我总结id是{post_id}的帖子,","你是一个资深的帖子总结师，你可以用精短的话语总结出一个帖子的精要内容")

def post_count(keyword)-> int:
    sql = "select count(*) as total from posts where title like %s or content like %s"
    return sl.query(sql,(f"%{keyword}%",f"%{keyword}%"))[0]["total"]

def save_ImgService(file,data: bytes):
    suffix = Path(file.filename).suffix.lower()
    if suffix not in [".png",".jpg","jpeg","webp"]:
        return {"result": False,"msg": "只支持png、jpg、jpeg、webp文件"}
    if len(data) >5 *1024*1024:
        return {"result":False,"msg":"最大支持5m"}
    img_name = uuid4().hex + suffix
    (pic_path / img_name).write_bytes(data)
    return {"result":True,"data":img_name}
    
def search_posts(keywords: str, limit: int=5):
    sql = """select p.id,p.title,p.content,p.user_id,p.created_at,u.username
            from posts p
            join user u on p.user_id = u.id
            where p.title like %s or p.content like %s
            limit %s"""
    rows = sl.query(sql,(f"%{keywords}%",f"%{keywords}%",limit))
    return [{"id":r["id"],"title":r["title"],"content":r["content"][:100]} for r in rows]

def find_post_by_user_id(user_id,page: int=1,size: int=10):
    offset = (page-1)*size
    sql = """select id,title,content,user_id,created_at
             from posts
             where user_id=%s
             order by created_at desc
             limit %s offset %s"""
    return sl.query(sql,(user_id,size,offset))

def find_post_count_by_user_id(user_id):
    sql = """select count(*) as totle from posts where user_id=%s"""
    return sl.query(sql,(user_id,))[0]["totle"]


def find_post_replies_to_me(user_id: int):
    sql = """select r.id, r.content as reply_text, r.created_at as reply_time,
       u.username as reply_user,
       p.id as post_id, p.title,
       c.content as my_text
       from comments r
       join comments c on c.id=r.parent_id
       join `user` u on u.id=r.user_id
       join posts p on p.id=r.post_Id
       where c.user_id=%s
       and r.user_id!=%s
       order by r.created_at desc"""
    return sl.query(sql,(user_id,user_id))


    