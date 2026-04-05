from fastapi import HTTPException
from app.core.logging import logger
from app.repositories.notification_repo import NotificationRepository
from app.workers.tasks import send_notification_task
from app.services.preference_service import PreferenceService
from app.services.template_service import TemplateService
from app.utils.rate_limiter import check_rate_limit


class NotificationService:

    @staticmethod
    async def create_notification(data: dict):
        # Idempotency
        logger.info(f"Checking idempotency for key {data['idempotency_key']}")
        existing = await NotificationRepository.get_by_idempotency(
            data["idempotency_key"]
        )
        if existing:
            return existing

        # Rate limiting
        logger.info(f"Applying rate limit for user {data['user_id']}")
        if not check_rate_limit(data["user_id"]):
            raise HTTPException(status_code=429, detail="Rate limit exceeded")
        
        # Apply user preferences
        logger.info(f"Filtering channels based on preferences")
        prefs = await PreferenceService.get_preferences(data["user_id"])

        allowed_channels = [
            ch for ch in data["channels"] if prefs.get(ch, False)
        ]

        if not allowed_channels:
            raise HTTPException(
                status_code=400,
                detail="No allowed channels for user"
            )

        data["channels"] = allowed_channels

        # Render template
        logger.info(f"Rendering template {data['template_id']}")
        try:
            message = await TemplateService.render(
                data["template_id"], data["payload"]
            )
        except Exception:
            raise HTTPException(
                status_code=404,
                detail="Template not found"
            )

        data["message"] = message

        # Save notification
        logger.info(f"Saving notification to DB")
        notification = await NotificationRepository.create(data)

        priority_queue_map = {
            "critical": "critical",
            "high": "high",
            "normal": "normal",
            "low": "low"
        }

        queue = priority_queue_map.get(data["priority"], "normal")

        logger.info(f"Sending to queue: {queue}")
        send_notification_task.apply_async(
            args=[notification],
            queue=queue
        )

        return notification