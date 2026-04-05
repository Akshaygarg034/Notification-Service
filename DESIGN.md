# Notification Service - System Design

## 1. Overview

This system is designed to handle high-throughput, reliable notification delivery across multiple channels (Email, SMS, Push). It ensures scalability, fault tolerance, and extensibility.

---

## 2. High-Level Architecture

Client → FastAPI → MongoDB → Redis (Queue + Rate Limit) → Celery Workers → External Providers (Mocked)

---

## 3. Key Components

### API Layer (FastAPI)
- Handles incoming requests
- Performs validation
- Delegates logic to service layer

### Service Layer
- Core business logic
- Handles:
  - Idempotency
  - Rate limiting
  - Template rendering
  - Preference filtering

### Database (MongoDB)
Collections:
- notifications
- user_preferences
- templates

Chosen for:
- Flexible schema
- Fast iteration

### Queue System (Redis + Celery)
- Decouples request from processing
- Ensures async execution
- Supports retries and priority queues

---

## 4. Notification Flow

1. Client sends request
2. API validates input
3. Idempotency check prevents duplicates
4. Rate limiting enforced per user
5. User preferences applied
6. Template rendered
7. Notification stored in DB
8. Task pushed to queue (based on priority)
9. Worker processes notification
10. Status updated

---

## 5. Priority Handling

Separate queues used:
- critical
- high
- normal
- low

Workers consume from all queues, ensuring high-priority tasks are processed first.

---

## 6. Failure Handling & Retry

- Celery handles retries automatically
- Exponential backoff used (2^retry)
- Max retries: 3

Failure scenarios handled:
- Temporary provider failure
- Network issues

---

## 7. Rate Limiting

- Implemented using Redis
- Key: user:{user_id}:count
- Limit: 100 requests/hour

Reason:
- Redis is fast and in-memory
- Supports TTL-based expiration

---

## 8. Idempotency

- Prevents duplicate notifications
- Uses unique idempotency_key

---

## 9. Scalability Considerations

- Stateless API → horizontal scaling
- Workers can be scaled independently
- Redis queue enables distributed processing

Future improvements:
- Replace Redis with Kafka for large-scale systems
- Add partitioning/sharding for MongoDB

---

## 10. Trade-offs

| Decision | Reason |
|--------|--------|
| MongoDB over PostgreSQL | Flexible schema |
| Redis over Kafka | Simplicity |
| Celery | Mature and easy to use |

---

## 11. Assumptions

- External notification providers are mocked
- Authentication handled externally
- User data exists in another service

---

## 12. Possible Enhancements

- Webhook support
- Analytics dashboard
- Circuit breaker for providers
- Dead-letter queues
