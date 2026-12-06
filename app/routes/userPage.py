from fastapi import APIRouter,Request
from fastapi.templating import Jinja2Templates
from app.config import templates_dir
from fastapi import Form
from app.schemas.user import UserLoginForm
import app.services.userService as us

userRouter = APIRouter()
template = Jinja2Templates(directory=templates_dir)

@userRouter.get("/login")
def userLoginPage(request:Request):
    return template.TemplateResponse(request,name="login.html",context={})


@userRouter.post("/userLogin")
def userLoginRoute(form: UserLoginForm):
    result = us.userLoginService(form.username,form.password)
    return {"result":result}

@userRouter.post("/userSign")
def userSignRoute(form: UserLoginForm):
    result = us.userSignService(form.username,form.password)
    return {"result":result}

