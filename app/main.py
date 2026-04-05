from fastapi import FastAPI
from app.api.notification import router as notification_router
from app.api.user import router as user_router

app = FastAPI(title="Notification Service")

app.include_router(notification_router)
app.include_router(user_router)

@app.get("/")
def health():
    return {"status": "running"}