# app/core/celery_app.py
from celery import Celery

from app.core.config import settings

celery_app = Celery(
    "subscription_tracker",
    broker=settings.effective_celery_broker,
    backend=settings.effective_celery_backend,
)

# Базовая конфигурация 
celery_app.conf.update(
    task_serializer="json",
    accept_content=["json"],
    result_serializer="json",
    timezome="UTC",
    enable_utc=True,
)