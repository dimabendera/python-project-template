from enum import Enum
from pydantic import BaseModel
from configs import config


# Проверка, что версия это строка и по умолчанию версия равна config.api.version
class ApiVersion(BaseModel):
    version: str = config.api.version
