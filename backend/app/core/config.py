from functools import lru_cache
from pydantic import BaseSettings, AnyUrl


class Settings(BaseSettings):
    app_name: str = "Masjid Platform"
    environment: str = "development"
    database_url: AnyUrl = "postgresql+psycopg2://masjid:masjid@localhost:5432/masjid"
    redis_url: str = "redis://localhost:6379/0"
    jwt_secret: str = "change-me"
    jwt_issuer: str = "masjid-platform"
    jwt_audience: str = "masjid-platform-users"
    stripe_api_key: str = "sk_test_change_me"
    stripe_webhook_secret: str = "whsec_change_me"

    class Config:
        env_file = ".env"
        case_sensitive = False


@lru_cache()
def get_settings() -> Settings:
    return Settings()
