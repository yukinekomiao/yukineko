import app.db.sqlite as sl
import sqlite3
import app.agent as ag
from uuid import uuid4
from pathlib import Path
from app.config import pic_path
def findPostIndex(page: int,size: int=10):
    offset = (page-1)*size
    sql="""select p.id,p.title,p.content,p.user_id,p.created_at,u.username
            from posts p
            join user u on p.user_id = u.id
            order by p.created_at desc,p.id desc
            limit ? offset ?"""
    return sl.query(sql,(size,offset))


def findPostContentById(post_id):
    sql="""select p.id,p.title,p.content,p.created_at,u.username,p.img_name
            from posts p
            join user u on p.user_id=u.id
            where p.id=?"""
    rows=sl.query(sql,(post_id,))
    return rows[0] if rows else None


def addPostService(user_id,title,content,img_name=None):
    img_name = img_name or None
    sql="""Insert into posts (user_id,title,content,img_name) values(?,?,?,?)"""
    return sl.insert(sql,(user_id,title,content,img_name)) 

def summarize_post(post_id)-> str | None:
    return ag.run(f"帮我总结id是{post_id}的帖子,")

def post_count()-> int:
    sql = "select count(*) as total from posts"
    return sl.query(sql,())[0]["total"]

def save_ImgService(file,data: bytes):
    suffix = Path(file.filename).suffix.lower()
    if suffix not in [".png",".jpg","jpeg","webp"]:
        return {"result": False,"msg": "只支持png、jpg、jpeg、webp文件"}
    if len(data) >5 *1024*1024:
        return {"result":False,"msg":"最大支持5m"}
    img_name = uuid4().hex + suffix
    (pic_path / img_name).write_bytes(data)
    return {"result":True,"data":img_name}
    
    
    
    