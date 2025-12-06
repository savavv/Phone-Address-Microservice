import os
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    REDIS_HOST: str = os.getenv("REDIS_HOST", "redis")
    REDIS_PORT: int = int(os.getenv("REDIS_PORT", 6379))
    REDIS_DB: int = int(os.getenv("REDIS_DB", 0))
    KEY_PREFIX: str = "phone_addr:"

settings = Settings()
