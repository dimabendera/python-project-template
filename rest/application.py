from fastapi import FastAPI
from fastapi.exceptions import RequestValidationError
from starlette.exceptions import HTTPException
from rest.routes import get_router
from rest.errors.base import (
    http_error_handler,
    http422_error_handler,
    server_error_handler,
    error_logging_middleware,
)


def get_application() -> FastAPI:
    # Create application
    application = FastAPI()

    # Register exceptions handlers
    application.middleware("http")(error_logging_middleware)
    application.add_exception_handler(HTTPException, http_error_handler)
    application.add_exception_handler(RequestValidationError, http422_error_handler)
    application.add_exception_handler(Exception, server_error_handler)

    # Initial routes
    application.include_router(get_router())

    return application
