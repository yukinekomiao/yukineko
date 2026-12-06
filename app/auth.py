from datetime import datetime,timedelta,timezone
from fastapi import Request,Depends,HTTPException
import jwt
from app.config import SECRET_KEY
def create_token(user_id: int) -> str:
    payload = {
         "sub": str(user_id),
         "exp": datetime.now(timezone.utc) + timedelta(hours=24)
    }
    return jwt.encode(payload,SECRET_KEY,algorithm="HS256")

def verify_token(token: str) -> int | None:
    try:
        payload = jwt.decode(token,SECRET_KEY,algorithms=["HS256"])
        return int(payload["sub"])
    except jwt.PyJWTError:
        return None

def current_user(request: Request) ->int:
    token = request.cookies.get("token")
    user_id = verify_token(token) if token else None
    if user_id is None:
        raise HTTPException(status_code=401,detail="未登录")
    return user_id
   