# Notification Service

## Overview
This service handles multi-channel notifications (Email, SMS, Push) with support for priorities, retries, and user preferences.

## Tech Stack
- FastAPI (API framework)
- MongoDB Atlas (Database)
- Redis (Queue + Rate Limiting)
- Celery (Async task processing)

## Features
- Multi-channel notifications
- User preferences (opt-in/out)
- Priority-based processing
- Template rendering
- Delivery tracking
- Retry mechanism with exponential backoff
- Rate limiting (100 req/hour/user)
- Batch API

## Setup Instructions

### 1. Install dependencies
pip install -r requirements.txt

### 2. Setup environment
- Create `.env`:
- Add the following configuration:
```bash
MONGO_URL=<your_mogodb_atlas_url>
DB_NAME=notification_db
REDIS_URL=redis://localhost:6379/0
```

### 3. Start Redis

### 4. Run API
```bash
uvicorn app.main:app --reload
```

### 5. Run Celery
```bash
# Critical Worker (highest priority)
celery -A app.workers.celery_app worker --pool=solo -Q critical --loglevel=info

# High priority
celery -A app.workers.celery_app worker --pool=solo -Q high --loglevel=info

# Normal + Low priority
celery -A app.workers.celery_app worker --pool=solo -Q normal,low --loglevel=info
```

## API Docs
Available at:
http://localhost:8000/docs

## Assumptions
- No authentication required
- External providers are mocked
- Templates stored in DB