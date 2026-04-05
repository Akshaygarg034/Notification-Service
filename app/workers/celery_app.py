from celery import Celery
from app.core.config import settings

celery = Celery(
    "notification_service",
    broker=settings.REDIS_URL,
    backend=settings.REDIS_URL,
)

celery.autodiscover_tasks(["app.workers"])