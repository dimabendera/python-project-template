import os
import sys
import traceback
from typing import Union
import ujson
from fastapi import HTTPException
from fastapi.exceptions import RequestValidationError
from pydantic import ValidationError
from starlette.requests import Request
from starlette.responses import JSONResponse, Response
from starlette.status import HTTP_422_UNPROCESSABLE_ENTITY
import logging
from logging.handlers import RotatingFileHandler

# Налаштування логера
dir_path = os.path.dirname(os.path.realpath(__file__))
logger = logging.getLogger("my_error_logger")
logger.setLevel(logging.ERROR)
handler = RotatingFileHandler(os.path.join(dir_path, "../../data/log/app_errors.log"), maxBytes=10000, backupCount=1)
formatter = logging.Formatter("%(asctime)s - %(levelname)s - %(message)s")
handler.setFormatter(formatter)
logger.addHandler(handler)


# Функція middleware
async def error_logging_middleware(request: Request, call_next):
    try:
        response = await call_next(request)
        return response
    except Exception as e:
        logger.error(f"Error: {e} - Path: {request.url.path}")
        return JSONResponse(
            status_code=500,
            content={"message": "Internal Server Error"},
        )


async def http_error_handler(_: Request, exc: HTTPException) -> JSONResponse:
    print('!!! http_error_handler !!!')
    return JSONResponse(
        {"error": exc.detail},
        status_code=exc.status_code
    )


async def http422_error_handler(_: Request,
                                exc: Union[RequestValidationError, ValidationError]
                                ) -> JSONResponse:
    print('!!! http422_error_handler !!!')
    return JSONResponse(
        {"errors": exc.errors()},
        status_code=HTTP_422_UNPROCESSABLE_ENTITY,
    )


async def server_error_handler(_: Request, exc: Exception) -> Response:
    print('!!! server_error_handler !!!')
    exc_type, exc_value, exc_tb = sys.exc_info()
    traceback.print_exception(exc_type, exc_value, exc_tb)
    return Response(
        ujson.dumps({'error': str(exc)}),
        status_code=500
    )
