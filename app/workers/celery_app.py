from celery import Celery
from app.core.config import settings

celery = Celery(
    "notification_service",
    broker=settings.REDIS_URL,
    backend=settings.REDIS_URL,
)

celery.conf.task_routes = {
    "app.workers.tasks.send_notification_task": {
        "queue": "default"
    },
}

celery.autodiscover_tasks(["app.workers"])