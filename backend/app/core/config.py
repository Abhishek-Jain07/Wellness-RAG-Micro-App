
import os
from pydantic_settings import BaseSettings
from functools import lru_cache

class Settings(BaseSettings):
    APP_NAME: str = "Wellness RAG App"
    API_V1_STR: str = "/api/v1"
    GEMINI_API_KEY: str
    MONGODB_URL: str
    DB_NAME: str
    LOG_COLLECTION: str
    CHUNK_SIZE: int = 500
    CHUNK_OVERLAP: int = 50

    class Config:
        env_file = ".env"

@lru_cache()
def get_settings():
    return Settings()
