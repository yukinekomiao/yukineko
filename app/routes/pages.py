from fastapi import APIRouter,Request
from fastapi.templating import Jinja2Templates
from app.config import templates_dir
import app.services.ranking as service
router = APIRouter()
templates = Jinja2Templates(directory=templates_dir)

@router.get("/")
def index(request:Request):
    rows = service.top_by_play(10)
    return templates.TemplateResponse(request,name="index.html",context={"rows":rows})


