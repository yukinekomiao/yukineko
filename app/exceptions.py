from fastapi import Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse


def register(app):
    @app.exception_handler(RequestValidationError)
    def handle(request:Request,exc:RequestValidationError):
        return JSONResponse(
                            {"result":False,"msg":exc.errors()[0]["msg"].removeprefix("Value error, ")},
                            status_code=400
                        )