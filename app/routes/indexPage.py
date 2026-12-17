from fastapi import APIRouter,Request,Depends
from fastapi.templating import Jinja2Templates
from app.config import templates_dir
import app.services.postservice as ps
import app.services.userService as us
from app.auth import current_user
from app.config import PAGE_SIZE
router = APIRouter()
templates = Jinja2Templates(directory=templates_dir)




@router.get("/")
def index(request:Request,page: int=1,keyword: str="",user_id: int=Depends(current_user)):
    pages= (ps.post_count(keyword) + PAGE_SIZE - 1) // PAGE_SIZE
    pages = pages = max(pages, 1)
    page = 1 if page<1 else page
    page = pages if page>pages else page
    postlist=ps.findPostIndex(page,keyword)
    username=us.findUsernameByid(user_id)
    return templates.TemplateResponse(request,name="index.html",
                                      context={"posts":postlist,"username":username,"page":page,"pages":pages,"keyword":keyword})


