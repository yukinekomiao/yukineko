from fastapi import Request,APIRouter,Depends
from fastapi.templating import Jinja2Templates
from app.auth import current_user
from app.services import postservice as ps
from app.schemas.postForm import postForm
from app.config import templates_dir
from app.services import userService as us
postRoute = APIRouter()
template = Jinja2Templates(directory=templates_dir)
@postRoute.get("/post/new")
def newPostRoute(request: Request,user_id: int=Depends(current_user)):
    username = us.findUsernameByid(user_id)
    return template.TemplateResponse(request,"post_add.html",context={"username":username})

@postRoute.post("/post/new/add")
def addPostRoute(form: postForm,user_id: int=Depends(current_user)):
    bl=ps.addPostService(user_id,form.title,form.content)
    if bl:
        return {"result": True, "data": ""}
    return {"result": False, "msg": "发布失败"}

@postRoute.get("/post/{post_id}")
def findPostRoute(request: Request,post_id: int,user_id: int=Depends(current_user)):
    username = us.findUsernameByid(user_id)
    content = ps.findPostContentById(post_id)
    return template.TemplateResponse(request,"post_detail.html",context={"username":username,"post":content})

    