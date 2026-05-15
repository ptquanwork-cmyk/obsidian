from __future__ import annotations

from pydantic import BaseModel, Field


class RefreshRequest(BaseModel):
    force_reprocess: bool = False
    source_type: str = Field(default="news", pattern="^(news|pdf|social)$")


class RefreshResult(BaseModel):
    job_id: str | None = None
    processed_count: int
    skipped_count: int
    failed_count: int
    processed: list[str]
    skipped: list[str]
    errors: list[dict[str, str]]


class ManifestEntry(BaseModel):
    raw_path: str
    source_type: str
    checksum: str
    status: str

