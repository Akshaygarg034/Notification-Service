from fastapi import APIRouter
from app.schemas.notification import NotificationCreate
from app.services.notification_service import NotificationService
from app.repositories.notification_repo import NotificationRepository

router = APIRouter()


@router.post("/notifications")
async def create_notification(request: NotificationCreate):
    return await NotificationService.create_notification(request.dict())


@router.get("/notifications/{id}")
async def get_notification(id: str):
    return await NotificationRepository.get_by_id(id)