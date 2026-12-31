import redis.asyncio as redis

from agent.src.core.config import Settings, get_settings

settings: Settings = get_settings()

redis_pool = redis.ConnectionPool(
    host=settings.REDIS_HOST,
    port=settings.REDIS_PORT,
    password=settings.REDIS_PASSWORD,
    db=settings.REDIS_DB,
    decode_responses=True,
    encoding="utf-8",
)

#_开头认为是 私有变量，不暴露出去
_redis_client = redis.Redis(connection_pool=redis_pool)

async def get_redis_client() -> redis.Redis:

    return _redis_client
