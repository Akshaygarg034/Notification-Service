from fastapi import FastAPI
from app.api.notification import router as notification_router

app = FastAPI(title="Notification Service")

app.include_router(notification_router)

@app.get("/")
def health():
    return {"status": "running"}