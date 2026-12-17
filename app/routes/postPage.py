from fastapi import Request,APIRouter,Depends,UploadFile
from fastapi.templating import Jinja2Templates
from app.auth import current_user
from app.services import postservice as ps
from app.schemas.postForm import postForm
from app.schemas.commentForm import commentForm
from app.config import templates_dir
from app.services import userService as us
from app.config import PAGE_SIZE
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
    if bl is not None:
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
    comments = ps.findPostComment_by_postId(post_id)
    tops = [c for c in comments if c["parent_id"] is None]
    replies = {}
    for c in comments:
        if c["parent_id"] is not None:
            replies.setdefault(c["parent_id"],[]).append(c)
    return template.TemplateResponse(request,"post_detail.html",context={"username":username,"post":content,"tops":tops,"replies":replies})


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

@postRoute.post("/post/addComment")
def add_Comment(commentForm: commentForm,user_id: int = Depends(current_user)):
    bl = ps.add_comment(commentForm.post_id,user_id,commentForm.content,commentForm.parent_id)
    
    if bl is not None:
        return {"result":True,"data":{}}
    return {"result":False,"msg":"评论失败！"}

@postRoute.get("/me")
def find_post_by_userid(request: Request,page: int=1,user_id: int = Depends(current_user)):
    count = ps.find_post_count_by_user_id(user_id)
    pages = max((count+PAGE_SIZE-1)//PAGE_SIZE,1)
    username = us.findUsernameByid(user_id)
    page = max(page,1)
    page = min(pages,page) 
    rows = ps.find_post_by_user_id(user_id,page,PAGE_SIZE)
    return template.TemplateResponse(request,"userpost.html",context={"username":username,
                                                                      "page":page,"pages":pages,"rows":rows})


@postRoute.get("/replies")
def find_replies_by_id(request: Request,user_id: int=Depends(current_user)):   
    replies = ps.find_post_replies_to_me(user_id)
    username = us.findUsernameByid(user_id)
    return template.TemplateResponse(request,"userReplies.html",context={"username":username,"replies":replies})