from pydantic import BaseModel
from typing import List, Dict
from enum import Enum


class Priority(str, Enum):
    critical = "critical"
    high = "high"
    normal = "normal"
    low = "low"


class NotificationCreate(BaseModel):
    user_id: str
    channels: List[str]
    template_id: str
    payload: Dict[str, str]
    priority: Priority
    idempotency_key: str


class BatchNotification(BaseModel):
    notifications: List[NotificationCreate]