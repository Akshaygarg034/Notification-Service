from app.repositories.user_repo import UserRepository


class PreferenceService:

    @staticmethod
    async def set_preferences(user_id: str, preferences: dict):
        await UserRepository.set_preferences(user_id, preferences)

    @staticmethod
    async def get_preferences(user_id: str):
        return await UserRepository.get_preferences(user_id)