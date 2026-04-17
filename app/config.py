from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    port: int = 8000
    redis_url: str = "redis://redis:6379/0"
    agent_api_key: str = "change-me-in-production"
    log_level: str = "INFO"
    rate_limit_per_minute: int = 60
    monthly_budget_usd: float = 10.0
    history_turns: int = 10

    model_config = {
        "env_file": ".env",
        "extra": "ignore",
    }

settings = Settings()
