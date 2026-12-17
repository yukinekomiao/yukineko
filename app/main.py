from fastapi import FastAPI
from app.routes import indexPage,postPage,userPage,ask
from fastapi.staticfiles import StaticFiles
from app.config import static_dir,pic_path
from app import exceptions
import app.logging_conf as lc
app=FastAPI(title="Yukineko社区论坛")
app.include_router(indexPage.router)
app.include_router(userPage.userRouter)
app.include_router(postPage.postRoute)
app.include_router(ask.askRouter)
app.mount("/static",StaticFiles(directory=static_dir),name="static")
app.mount("/pic",StaticFiles(directory=pic_path),name="pic")
lc.setup()
exceptions.register(app)

