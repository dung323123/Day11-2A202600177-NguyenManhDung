import time
import redis
from fastapi import Depends, HTTPException
from .auth import verify_api_key
from .config import settings

r = redis.from_url(settings.redis_url, decode_responses=True)


def check_rate_limit(user_id: str = Depends(verify_api_key)):
    now_ms = int(time.time() * 1000)
    window_ms = 60_000
    key = f"rate_limit:{user_id}"

    # Sliding-window via sorted set (score = timestamp ms)
    r.zremrangebyscore(key, 0, now_ms - window_ms)
    current = r.zcard(key)
    limit = settings.rate_limit_per_minute

    if current >= limit:
        retry_after = 60
        raise HTTPException(
            status_code=429,
            detail={
                "error": "Rate limit exceeded",
                "limit": limit,
                "window_seconds": 60,
                "retry_after_seconds": retry_after,
            },
            headers={"Retry-After": str(retry_after)},
        )

    member = f"{now_ms}-{time.time_ns()}"
    r.zadd(key, {member: now_ms})
    r.expire(key, 120)
