from fastapi import APIRouter,Request,Depends
from fastapi.templating import Jinja2Templates
from app.config import templates_dir
import app.services.postservice as ps
import app.services.userService as us
from app.auth import current_user
router = APIRouter()
templates = Jinja2Templates(directory=templates_dir)

# @router.get("/")
# def index(request:Request):
#     # rows = service.top_by_play(10)
#     return templates.TemplateResponse(request,name="index.html",context={"rows":rows})


@router.get("/")
def index(request:Request,user_id: int=Depends(current_user)):
    postlist=ps.findPostIndex()
    username=us.findUsernameByid(user_id)
    return templates.TemplateResponse(request,name="index.html",context={"posts":postlist,"username":username})
    