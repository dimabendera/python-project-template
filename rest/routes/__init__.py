from fastapi import APIRouter
from rest.validation.base import ApiVersion
from rest.controllers.base import get_version


def get_router() -> APIRouter:
    router = APIRouter()
    router.get('/version', response_model=ApiVersion)(get_version)

    return router
