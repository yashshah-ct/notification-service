# Notification Service

Consumes user.created and order.created from RabbitMQ. Sends mock email and stores notification log. No public business API.

## Endpoints

- GET /health - Health check
- GET /metrics - Prometheus metrics

## Run

```bash
docker compose up --build
```

Service runs on port 8002 (mapped from 8000).
