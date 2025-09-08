from configs import config
from rest.validation.base import ApiVersion


async def get_version():
    return ApiVersion(version=config.api.version)
