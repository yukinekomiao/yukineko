from fastapi import FastAPI
from app.routes import pages
from app.routes import userPage
from fastapi.staticfiles import StaticFiles
from app.config import static_dir
app=FastAPI(title="b站排行榜")
app.include_router(pages.router)
app.include_router(userPage.userRouter)

app.mount("/static",StaticFiles(directory=static_dir),name="static")