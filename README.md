# Subscription Tracker API

REST API для учета личных подписок и напоминаний о предстоящих списаниях.

## Стек
Python, FastAPI, PostgreSQL, SQLAlchemy, Alembic, Celery, Redis, Docker

## Быстрый старт

```bash
cp .env.example .env
docker compose up --build
```

- API: http://localhost:8000/docs
- HEALTH: http://localhost:8000/health
- Flower (monitoring profile): http://localhost:5555
- ![CI](https://github.com/samznaeshh/Subscription_Tracker_API/actions/workflows/ci.yml/badge.svg)