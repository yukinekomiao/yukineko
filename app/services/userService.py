import app.db.sqlite as sl
import app.security as pswhash
def userLoginService(username,password) ->bool:
    sql="select password_hash from user where username=?"
    u=sl.query(sql,(username,))
    if not u:
       return False
    return pswhash.verify_password(password,u[0]["password_hash"])

def userSignService(username,password) ->bool:
    password_hash=pswhash.hash_password(password)
    sql="insert into user (username,password_hash) values(?,?)"
    return sl.insert(sql,(username,password_hash))
