from fastapi import Request,APIRouter,Depends,UploadFile
from fastapi.templating import Jinja2Templates
from app.auth import current_user
from app.services import postservice as ps
from app.schemas.postForm import postForm
from app.config import templates_dir
from app.services import userService as us
postRoute = APIRouter()
template = Jinja2Templates(directory=templates_dir)
import logging
logger = logging.getLogger(__name__)

@postRoute.get("/post/new")
def newPostRoute(request: Request,user_id: int=Depends(current_user)):
    username = us.findUsernameByid(user_id)
    return template.TemplateResponse(request,"post_add.html",context={"username":username})

@postRoute.post("/post/new/add")
def addPostRoute(form: postForm,user_id: int=Depends(current_user)):
    bl=ps.addPostService(user_id,form.title,form.content,form.img_name)
    if bl:
        logger.info("用户%s发了一贴",user_id)
        return {"result": True, "data": ""}
    logging.warning("用户%s发布失败",user_id)
    return {"result": False, "msg": "发布失败"}

@postRoute.get("/post/{post_id}")
def findPostRoute(request: Request,post_id: int,user_id: int=Depends(current_user)):
    username = us.findUsernameByid(user_id)
    content = ps.findPostContentById(post_id)
    if content is None:
        return template.TemplateResponse(request,"404.html",context={},status_code=404)
    return template.TemplateResponse(request,"post_detail.html",context={"username":username,"post":content})


@postRoute.get("/post/{post_id}/summay")
def postSummay(post_id: int,user_id: int=Depends(current_user)):
    summ = ps.summarize_post(post_id)
    if summ is None:
        return {"result":False,"msg":"帖子不存在"}
    return {"result":True,"data":summ}

@postRoute.post("/upload")
async def uploadImg(img: UploadFile,user_id:int =Depends(current_user)):
    data = await img.read()
    return ps.save_ImgService(img,data)
        