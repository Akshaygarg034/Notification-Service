from app.repositories.notification_repo import NotificationRepository
from app.workers.tasks import send_notification_task


class NotificationService:

    @staticmethod
    async def create_notification(data: dict):

        # Idempotency
        existing = await NotificationRepository.get_by_idempotency(
            data["idempotency_key"]
        )
        if existing:
            return existing

        notification = await NotificationRepository.create(data)

        # Send async
        send_notification_task.delay(notification)

        return notification