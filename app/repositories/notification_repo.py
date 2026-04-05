from app.core.db import db
from datetime import datetime
import uuid


class NotificationRepository:

    @staticmethod
    async def create(data: dict):
        data["_id"] = str(uuid.uuid4())
        data["status"] = "pending"
        data["retry_count"] = 0
        data["created_at"] = datetime.utcnow()

        await db.notifications.insert_one(data)
        return data

    @staticmethod
    async def get_by_id(notification_id: str):
        return await db.notifications.find_one({"_id": notification_id})

    @staticmethod
    async def get_by_idempotency(key: str):
        return await db.notifications.find_one({"idempotency_key": key})

    @staticmethod
    async def update_status(notification_id: str, status: str):
        await db.notifications.update_one(
            {"_id": notification_id},
            {"$set": {"status": status}}
        )

    @staticmethod
    async def get_by_user(user_id: str):
        cursor = db.notifications.find({"user_id": user_id})
        return await cursor.to_list(length=100)