from __future__ import annotations

from enum import StrEnum


class EventType(StrEnum):
    SOURCE_DETECTED = "source.detected"
    SOURCE_PARSED = "source.parsed"
    ITEM_CLASSIFIED = "item.classified"
    REPORT_GENERATED = "report.generated"
    DASHBOARD_SYNCED = "dashboard.synced"
    SOURCE_ARCHIVED = "source.archived"
    PIPELINE_FAILED = "pipeline.failed"


def event_payload(event_type: EventType, **payload: object) -> dict[str, object]:
    return {"type": event_type.value, "payload": payload}

