from __future__ import annotations

from fastapi import APIRouter, Query

from app.schemas.common import ApiEnvelope
from app.services.search_service import SearchService

router = APIRouter()


@router.get("", response_model=ApiEnvelope[list[dict]])
async def search(q: str = Query(min_length=1, max_length=200)) -> ApiEnvelope[list[dict]]:
    return ApiEnvelope(data=SearchService().semantic_placeholder(q))

