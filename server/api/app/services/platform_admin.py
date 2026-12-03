from app.core.errors import AppError
from app.core.settings import Settings, get_settings
from app.db.models import User


def is_platform_admin(user: User, settings: Settings | None = None) -> bool:
    s = settings or get_settings()
    return user.email.lower() in s.platform_admin_email_set()


def require_platform_admin(user: User, settings: Settings | None = None) -> None:
    if not is_platform_admin(user, settings):
        raise AppError("FORBIDDEN", "Platform admin required", status_code=403)
