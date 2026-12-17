from fastapi import Request,HTTPException
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse,RedirectResponse
import logging

log = logging.getLogger(__name__)
def register(app):
    @app.exception_handler(RequestValidationError)
    def rv_handle(request:Request,exc:RequestValidationError):
        log.warning("参数校验失败:%s %s",request.method,request.url.path)
        return JSONResponse(
                            {"result":False,"msg":exc.errors()[0]["msg"].removeprefix("Value error, ")},
                            status_code=400
                        )
    @app.exception_handler(HTTPException)
    def http_handle(request: Request,exc: HTTPException):
        log.warning("请求被拒: %s %s",request.method,request.url.path)
        if exc.status_code == 401 and "text/html" in request.headers.get("accept",""):
             return RedirectResponse("/login",status_code=303)
        return JSONResponse(
                                    {"result":False,"msg":exc.detail},
                                    status_code = exc.status_code
                                )

    @app.exception_handler(Exception)
    def ex_handle(request: Request,exc: Exception):
            log.exception("未处理异常:%s %s",request.method,request.url.path)
            return JSONResponse(
                                        {"result":False,"msg": "服务器内部错误"},
                                        status_code=500
                                    )


