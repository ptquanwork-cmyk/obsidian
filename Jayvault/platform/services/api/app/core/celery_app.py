from __future__ import annotations

from celery import Celery

from app.config import settings

celery_app = Celery(
    "jayvault",
    broker=settings.redis_url,
    backend=settings.redis_url,
)

celery_app.conf.update(
    task_serializer="json",
    result_serializer="json",
    accept_content=["json"],
    task_track_started=True,
    task_time_limit=900,
    worker_prefetch_multiplier=1,
)

