from __future__ import annotations

from typing import Any, TypedDict


class IntelligenceState(TypedDict, total=False):
    raw_path: str
    source_type: str
    metadata: dict[str, Any]
    content: str
    entities: list[str]
    companies: list[str]
    industries: list[str]
    category: str
    geography: str
    themes: list[str]
    thesis: str
    summary: str
    details: str
    market_impact: str
    risks: list[str]
    opportunities: list[str]
    wiki_path: str
    report_refs: list[dict[str, str]]
    errors: list[str]

