from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Runtime settings. Override via ANNOFORGE_* env vars."""

    model_config = SettingsConfigDict(env_prefix="ANNOFORGE_", env_file=".env", extra="ignore")

    app_name: str = "AnnoForge API"
    debug: bool = False

    # Dev default: SQLite. Production: postgresql+asyncpg://user:pass@host:5432/db
    database_url: str = "sqlite+aiosqlite:///./data/annoforge.db"
    # Create tables on startup (dev). Prefer Alembic in production.
    db_auto_create: bool = True

    jwt_secret: str = "dev-change-me-annoforge-jwt-secret"
    jwt_algorithm: str = "HS256"
    jwt_expire_minutes: int = 60 * 24

    redis_url: str = "redis://localhost:6379/0"
    media_backend: str = "local"  # local | minio
    media_local_root: str = "./data/media"
    minio_endpoint: str = "localhost:9000"
    minio_access_key: str = "minioadmin"
    minio_secret_key: str = "minioadmin"
    minio_bucket: str = "annoforge"
    minio_secure: bool = False
    celery_broker_url: str = "redis://localhost:6379/1"
    celery_eager: bool = True  # True for local/tests without Redis
    ml_base_url: str = "http://127.0.0.1:8001"
    prelabel_max_image_bytes: int = 16 * 1024 * 1024




@lru_cache
def get_settings() -> Settings:
    return Settings()
