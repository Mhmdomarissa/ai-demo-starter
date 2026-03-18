from functools import lru_cache

from pydantic import field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    project_name: str = "ai-demo-starter"

    api_host: str = "0.0.0.0"
    api_port: int = 8000
    api_reload: bool = True
    api_log_level: str = "INFO"
    backend_cors_origins: list[str] = ["http://localhost:3000"]

    database_url: str = "postgresql+asyncpg://aidemo:aidemo@postgres:5432/aidemo"
    redis_url: str = "redis://redis:6379/0"
    qdrant_url: str = "http://qdrant:6333"

    minio_endpoint: str = "minio:9000"
    minio_access_key: str = "minioadmin"
    minio_secret_key: str = "minioadmin"
    minio_bucket: str = "ai-demo-assets"
    minio_secure: bool = False

    ai_provider: str = "openai"
    ai_model: str = "gpt-4o-mini"
    openai_api_key: str | None = None
    gemini_api_key: str | None = None
    anthropic_api_key: str | None = None

    enable_auth: bool = False
    enable_rag: bool = False
    enable_storage: bool = True
    enable_background_jobs: bool = False

    @field_validator("backend_cors_origins", mode="before")
    @classmethod
    def split_cors_origins(cls, value: str | list[str]) -> list[str]:
        if isinstance(value, str):
            return [item.strip() for item in value.split(",") if item.strip()]
        return value


@lru_cache
def get_settings() -> Settings:
    return Settings()
