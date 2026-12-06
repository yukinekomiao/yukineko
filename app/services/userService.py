import app.db.sqlite as sl
import app.security as pswhash
def userLoginService(username,password) ->int | None:
    sql="select id,password_hash from user where username=?"
    u=sl.query(sql,(username,))
    if not u:
       return False
    bl = pswhash.verify_password(password,u[0]["password_hash"])
    if bl:
       return u[0]["id"]
    return None

def findUsernameByid(user_id) ->str:
    sql="select username from user where id=?"
    ulist=sl.query(sql,(user_id,))
    return ulist[0]["username"]

def userSignService(username,password) -> bool:
    password_hash=pswhash.hash_password(password)
    sql="insert into user (username,password_hash) values(?,?)"
    bl=sl.insert(sql,(username,password_hash))
    return bl
