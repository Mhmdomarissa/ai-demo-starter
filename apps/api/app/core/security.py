from app.core.config import Settings


def auth_enabled(settings: Settings) -> bool:
    return settings.enable_auth
