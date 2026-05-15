from __future__ import annotations

import asyncio

from app.core.celery_app import celery_app
from app.services.ingestion_service import IngestionService


@celery_app.task(name="jayvault.refresh_news")
def refresh_news_task(force_reprocess: bool = False) -> dict:
    return asyncio.run(IngestionService().refresh_news(force_reprocess=force_reprocess))

