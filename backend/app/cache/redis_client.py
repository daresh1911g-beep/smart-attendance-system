from redis.asyncio import Redis

from app.core.config import settings

redis_client = Redis.from_url(settings.REDIS_URL, decode_responses=True)


async def health_check() -> bool:
    try:
        return bool(await redis_client.ping())
    except Exception:
        return False
