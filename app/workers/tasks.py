import asyncio
from app.workers.celery_app import celery
from app.repositories.notification_repo import NotificationRepository
from app.core.logging import logger


@celery.task(bind=True, max_retries=3)
def send_notification_task(self, notification):
    queue = self.request.delivery_info.get("routing_key")
    logger.info(f"[QUEUE: {queue}] Processing notification {notification['_id']}")

    async def update():
        await NotificationRepository.update_status(notification["_id"], "sent")

    try:
        logger.info(f"Sending notification {notification['_id']}")

        asyncio.get_event_loop().run_until_complete(update())

    except Exception as e:
        raise self.retry(countdown=2 ** self.request.retries)