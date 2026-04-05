from celery import Celery
from app.core.config import settings

celery = Celery(
    "notification_service",
    broker=settings.REDIS_URL,
    backend=settings.REDIS_URL,
)

# 👇 Define queues explicitly
celery.conf.task_queues = {
    "critical": {},
    "high": {},
    "normal": {},
    "low": {},
}

# Optional default
celery.conf.task_default_queue = "normal"

# 👇 Make sure tasks are discovered
celery.autodiscover_tasks(["app.workers"])