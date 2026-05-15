from __future__ import annotations

from fastapi import APIRouter

from app.schemas.common import ApiEnvelope
from app.schemas.intelligence import DashboardData
from app.services.dashboard_service import DashboardService

router = APIRouter()


@router.get("", response_model=ApiEnvelope[DashboardData])
async def get_dashboard() -> ApiEnvelope[DashboardData]:
    return ApiEnvelope(data=DashboardData(**DashboardService().load()))


@router.get("/raw")
async def get_dashboard_raw() -> dict:
    return DashboardService().load()

