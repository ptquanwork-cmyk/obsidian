from __future__ import annotations

from pydantic import BaseModel


class ReportResponse(BaseModel):
    title: str
    type: str
    date: str
    path: str
    pdf_path: str | None = None


class PdfGenerationRequest(BaseModel):
    date: str
    report_type: str = "master"

