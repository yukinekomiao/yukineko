from fastapi import APIRouter,Depends,Request,Body
from app.auth import current_user
import app.agent as ag
from app.schemas.askForm import askForm

askRouter = APIRouter()

@askRouter.post("/ask")
def ask_index(form: askForm,user_id: int=Depends(current_user)):
    system = "你是一个论坛助手,你可以调用工具帮助搜贴子，或者总结帖子"
    return ag.run(user_id,form.question,system)