from fastapi import Header, HTTPException
from .config import settings


def verify_api_key(x_api_key: str = Header(...)):
    if x_api_key != settings.agent_api_key:
        raise HTTPException(status_code=401, detail="Invalid API key")
    # Single shared API key for lab, map to fixed user id.
    return "api-client"
