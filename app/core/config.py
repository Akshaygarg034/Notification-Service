import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    MONGO_URL = os.getenv("MONGO_URL")
    DB_NAME = os.getenv("DB_NAME", "notification_db")
    REDIS_URL = os.getenv("REDIS_URL")

settings = Settings()