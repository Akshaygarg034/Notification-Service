import redis
from app.core.config import settings

r = redis.Redis.from_url(settings.REDIS_URL)


def check_rate_limit(user_id: str, limit=2):

    key = f"user:{user_id}:count"

    current = r.get(key)

    if current and int(current) >= limit:
        return False

    pipe = r.pipeline()
    pipe.incr(key, 1)
    pipe.expire(key, 3600)  # 1 hour
    pipe.execute()

    return True