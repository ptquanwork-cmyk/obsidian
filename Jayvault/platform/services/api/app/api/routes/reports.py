from __future__ import annotations

from fastapi import APIRouter

from app.schemas.common import ApiEnvelope
from app.schemas.reports import ReportResponse
from app.services.report_service import ReportService

router = APIRouter()


@router.get("", response_model=ApiEnvelope[list[ReportResponse]])
async def list_reports() -> ApiEnvelope[list[ReportResponse]]:
    reports = [ReportResponse(title=item["title"], type=item["type"], date="", path=item["path"]) for item in ReportService().list_reports()]
    return ApiEnvelope(data=reports)

