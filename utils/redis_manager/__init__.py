from .redis_manager import RedisClient
from configs import config
from attributedict.collections import AttributeDict

redis_api = AttributeDict({})

for key in config.redis:
    print(key)
    redis_api[key] = RedisClient(**config.redis[key])
