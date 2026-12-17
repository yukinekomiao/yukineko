from fastapi import APIRouter,Request,Response,Depends
from fastapi.templating import Jinja2Templates
from fastapi.responses import RedirectResponse
from app.config import templates_dir
from fastapi import Form
from app.schemas.userLoginForm import UserLoginForm
import app.services.userService as us
from app.auth import create_token,current_user

userRouter = APIRouter()
template = Jinja2Templates(directory=templates_dir)

@userRouter.get("/login")
def userLoginPage(request:Request):
    return template.TemplateResponse(request,name="login.html",context={})


@userRouter.post("/userLogin")
def userLoginRoute(form: UserLoginForm,response: Response):
    user_id = us.userLoginService(form.username,form.password)
    if user_id is None:
        return {"result": False,"msg": "用户名或密码错误"}
    response.set_cookie(
        "token",create_token(user_id),httponly=True,samesite="lax",max_age=86400
    )
    return {"result": True,"data": ""}

@userRouter.post("/userSign")
def userSignRoute(form: UserLoginForm):
    bl = us.userSignService(form.username,form.password)
    if bl is not None:
        return {"result": True,"data":""}
    else:
        return {"result": False,"msg":"用户名已存在"}

@userRouter.get("/logout")
def userLogout():
    response=RedirectResponse("/login",status_code=303)
    response.delete_cookie("token")
    return response
