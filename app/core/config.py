# app/core/config.py
from pydantic import PostgresDsn, RedisDsn
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env", # автоматически читает .env
        env_file_encoding="utf-8",
        extra="ignore" # игнорировать лишнее переменные
    )

    # App
    app_name: str = "Subscription Tracker Api"
    debug: bool = False

    # Database
    database_url: PostgresDsn 

    # Redis / Celery
    redis_url: RedisDsn = "redis://localhost:6379/0"
    celery_broker_url: str | None = None 
    celery_result_backend: str | None = None

    # JWT 
    secret_key: str = "CHANGE_ME_IN_PRODACTION"
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 30
    refresh_token_expire_days: int = 7

    @property
    def effective_celery_broker(self) -> str:
        return self.celery_broker_url or str(self.redis_url)

    @property
    def effective_celery_backend(self) -> str:
        return self.celery_result_backend or str(self.redis_url)

# Глобальный синглтон настроек
settings = Settings()
