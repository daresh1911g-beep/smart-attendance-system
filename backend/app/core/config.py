from pydantic import ConfigDict, Field
from pydantic_settings import BaseSettings


class Settings(BaseSettings):  # type: ignore[misc]
    model_config = ConfigDict(env_file=".env", env_file_encoding="utf-8")

    PROJECT_NAME: str = "smart-attendance-backend"
    PROJECT_VERSION: str = "0.1.0"
    ENVIRONMENT: str = Field("development")

    DATABASE_URL: str = Field("postgresql+asyncpg://postgres:postgres@db:5432/attendance")
    REDIS_URL: str = Field("redis://redis:6379/0")

    CELERY_BROKER_URL: str = Field("redis://redis:6379/1")
    CELERY_RESULT_BACKEND: str = Field("redis://redis:6379/2")

    AUTHENTICATION_REQUIRED: bool = Field(False)
    API_KEY: str | None = Field(None)

    CORS_ORIGINS: list[str] = Field(["*"])


settings = Settings()
