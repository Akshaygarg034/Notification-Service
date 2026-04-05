from app.core.db import db


class UserRepository:

    @staticmethod
    async def set_preferences(user_id: str, preferences: dict):
        await db.user_preferences.update_one(
            {"user_id": user_id},
            {"$set": {"preferences": preferences}},
            upsert=True
        )

    @staticmethod
    async def get_preferences(user_id: str):
        user = await db.user_preferences.find_one({"user_id": user_id})
        return user["preferences"] if user else {
            "email": True,
            "sms": True,
            "push": True
        }