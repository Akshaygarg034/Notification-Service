from fastapi import APIRouter
from app.schemas.user import UserPreferences
from app.services.preference_service import PreferenceService

router = APIRouter()


@router.post("/users/{user_id}/preferences")
async def set_preferences(user_id: str, prefs: UserPreferences):
    await PreferenceService.set_preferences(user_id, prefs.dict())
    return {"message": "Preferences updated"}


@router.get("/users/{user_id}/preferences")
async def get_preferences(user_id: str):
    return await PreferenceService.get_preferences(user_id)