from __future__ import annotations

import uuid

from fastapi import APIRouter, BackgroundTasks

from app.schemas.common import ApiEnvelope, JobAccepted
from app.schemas.ingestion import RefreshRequest, RefreshResult
from app.services.ingestion_service import IngestionService

router = APIRouter()


@router.post("/refresh", response_model=ApiEnvelope[RefreshResult])
async def refresh_now(payload: RefreshRequest) -> ApiEnvelope[RefreshResult]:
    result = await IngestionService().refresh_news(force_reprocess=payload.force_reprocess)
    return ApiEnvelope(data=RefreshResult(job_id=None, **result))


@router.post("/refresh-async", response_model=ApiEnvelope[JobAccepted])
async def refresh_async(payload: RefreshRequest, background_tasks: BackgroundTasks) -> ApiEnvelope[JobAccepted]:
    job_id = str(uuid.uuid4())
    background_tasks.add_task(IngestionService().refresh_news, payload.force_reprocess)
    return ApiEnvelope(data=JobAccepted(job_id=job_id, status="accepted"))

