from __future__ import annotations

from datetime import date, datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field


class SourceRef(BaseModel):
    label: str
    url: str | None = None
    raw_path: str
    archive_path: str | None = None


class IntelligenceItemResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID | str
    date: date | str
    category: str
    industry: str | None = None
    geography: str
    title: str
    thesis: str | None = None
    summary: str
    details: str
    market_impact: str | None = None
    companies: list[str] = Field(default_factory=list)
    themes: list[str] = Field(default_factory=list)
    risks: list[str] = Field(default_factory=list)
    opportunities: list[str] = Field(default_factory=list)
    source: SourceRef | dict
    processed_at: datetime | str | None = None


class DashboardDay(BaseModel):
    date: str
    headline: str
    summary: str
    categories: list[dict]


class DashboardData(BaseModel):
    vaultName: str
    generatedAt: str
    dashboardVersion: str
    automation: dict
    reports: list[dict]
    pdfReports: list[dict]
    days: list[DashboardDay]

