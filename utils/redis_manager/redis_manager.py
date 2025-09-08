import redis


class RedisClient:
    def __init__(self, **pool_kwargs):
        self.pool = redis.ConnectionPool(**pool_kwargs)
        self.client = redis.Redis(connection_pool=self.pool)

    def get(self, key, default_value=None):
        value = self.client.get(key)
        if value is None:
            return default_value
        return value

    def set(self, key, value):
        return self.client.set(key, value)
