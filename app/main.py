import time
from datetime import datetime, timezone

import redis
from fastapi import FastAPI, Depends, HTTPException
from pydantic import BaseModel, Field

from .config import settings
from .auth import verify_api_key
from .rate_limiter import check_rate_limit
from .cost_guard import check_budget, record_spending

app = FastAPI()
START_TIME = time.time()
r = redis.from_url(settings.redis_url, decode_responses=True)


class AskRequest(BaseModel):
    question: str = Field(..., min_length=1, max_length=1000)


def _mock_llm(question: str, history: list[str]) -> str:
    # Minimal deterministic response for lab/demo.
    return f"[mock] You asked: '{question}'. Context messages: {len(history)}."

@app.get("/health")
def health():
    return {
        "status": "ok",
        "uptime_seconds": round(time.time() - START_TIME, 1),
        "timestamp": datetime.now(timezone.utc).isoformat(),
    }

@app.get("/ready")
def ready():
    try:
        r.ping()
    except Exception:
        raise HTTPException(status_code=503, detail="Redis not available")
    return {"ready": True}

@app.post("/ask")
def ask(
    body: AskRequest,
    user_id: str = Depends(verify_api_key),
    _rate_limit: None = Depends(check_rate_limit),
    _budget: None = Depends(check_budget)
):
    history_key = f"history:{user_id}"

    # 1. Get conversation history from Redis
    history = r.lrange(history_key, 0, -1)

    # 2. Call LLM
    answer = _mock_llm(body.question, history)

    # 3. Save to Redis
    r.rpush(history_key, f"user:{body.question}")
    r.rpush(history_key, f"assistant:{answer}")
    max_messages = max(2, settings.history_turns * 2)
    r.ltrim(history_key, -max_messages, -1)
    r.expire(history_key, 60 * 60 * 24)  # 24h conversation TTL

    # Approximate usage cost for demo budget-guard.
    input_tokens = max(1, len(body.question.split()))
    output_tokens = max(1, len(answer.split()))
    estimated_cost_usd = (input_tokens + output_tokens) * 0.000001
    spent = record_spending(user_id, estimated_cost_usd)

    # 4. Return response
    return {
        "question": body.question,
        "answer": answer,
        "history_messages": len(history) + 2,
        "budget_used_usd": round(spent, 6),
    }
