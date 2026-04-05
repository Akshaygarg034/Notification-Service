from fastapi import APIRouter
from app.schemas.notification import NotificationCreate
from app.services.notification_service import NotificationService
from app.repositories.notification_repo import NotificationRepository
from app.core.logging import logger

router = APIRouter()


@router.post("/notifications")
async def create_notification(request: NotificationCreate):
    logger.info(f"API called: create_notification for user {request.user_id}")
    return await NotificationService.create_notification(request.dict())


@router.get("/notifications/{id}")
async def get_notification(id: str):
    return await NotificationRepository.get_by_id(id)
    
@router.get("/users/{user_id}/notifications")
async def get_user_notifications(user_id: str):
    from app.repositories.notification_repo import NotificationRepository
    return await NotificationRepository.get_by_user(user_id)