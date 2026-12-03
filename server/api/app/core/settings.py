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

    # Email (O3): sink=console|smtp
    email_sink: str = "console"
    smtp_host: str = ""
    smtp_port: int = 587
    smtp_user: str = ""
    smtp_password: str = ""
    smtp_from: str = "noreply@annoforge.local"
    smtp_use_tls: bool = True

    # Platform admins (O4): comma-separated emails
    platform_admin_emails: str = ""

    # OIDC SSO (O7); empty disables
    oidc_issuer: str = ""
    oidc_client_id: str = ""
    oidc_client_secret: str = ""
    oidc_redirect_uri: str = "http://127.0.0.1:8000/api/v1/auth/oidc/callback"
    web_public_origin: str = "http://127.0.0.1:5173"

    # System logs (full-logging): persisted application logs for platform admins
    system_log_min_level: str = "INFO"
    system_log_retention_days: int = 14
    system_log_enabled: bool = True

    def platform_admin_email_set(self) -> set[str]:
        return {e.strip().lower() for e in self.platform_admin_emails.split(",") if e.strip()}


@lru_cache
def get_settings() -> Settings:
    return Settings()
