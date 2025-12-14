import json
import redis

from app.core.config import settings


class CacheClient:
    def __init__(self):
        self._client = redis.Redis(
            host=settings.REDIS_HOST,
            port=settings.REDIS_PORT,
            decode_responses=True,
        )

    def get(self, key: str):
        value = self._client.get(key)
        return json.loads(value) if value else None

    def set(self, key: str, value: dict):
        self._client.setex(
            key,
            settings.CACHE_TTL_SECONDS,
            json.dumps(value),
        )
