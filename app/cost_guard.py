from datetime import datetime, timezone

import redis
from fastapi import Depends, HTTPException

from .auth import verify_api_key
from .config import settings

r = redis.from_url(settings.redis_url, decode_responses=True)


def _current_month_key(user_id: str) -> str:
    month = datetime.now(timezone.utc).strftime("%Y-%m")
    return f"budget:{user_id}:{month}"


def check_budget(user_id: str = Depends(verify_api_key)):
    key = _current_month_key(user_id)
    spent = float(r.get(key) or 0.0)
    if spent >= settings.monthly_budget_usd:
        raise HTTPException(
            status_code=402,
            detail={
                "error": "Monthly budget exceeded",
                "used_usd": round(spent, 4),
                "budget_usd": settings.monthly_budget_usd,
            },
        )


def record_spending(user_id: str, amount_usd: float) -> float:
    key = _current_month_key(user_id)
    new_total = r.incrbyfloat(key, amount_usd)
    # Keep key for ~40 days to cover month rollover.
    r.expire(key, 60 * 60 * 24 * 40)
    return float(new_total)
