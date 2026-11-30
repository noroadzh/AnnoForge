from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Runtime settings. Infra URLs are placeholders until Compose wiring lands."""

    model_config = SettingsConfigDict(env_prefix="ANNOFORGE_", env_file=".env", extra="ignore")

    app_name: str = "AnnoForge API"
    debug: bool = False

    # Placeholders — not used by /health in this scaffold
    database_url: str = "postgresql+asyncpg://annoforge:annoforge@localhost:5432/annoforge"
    redis_url: str = "redis://localhost:6379/0"
    minio_endpoint: str = "localhost:9000"
    minio_access_key: str = "minioadmin"
    minio_secret_key: str = "minioadmin"
    minio_bucket: str = "annoforge"
    celery_broker_url: str = "redis://localhost:6379/1"


@lru_cache
def get_settings() -> Settings:
    return Settings()
