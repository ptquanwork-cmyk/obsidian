from __future__ import annotations

from pathlib import Path

from app.config import settings


class ReportService:
    def list_reports(self) -> list[dict[str, str]]:
        processed = settings.resolved_processed_path
        if not processed.exists():
            return []
        reports = []
        for path in processed.rglob("*"):
            if path.is_file() and path.suffix.lower() in {".md", ".pdf", ".html"}:
                reports.append(
                    {
                        "title": path.name,
                        "type": path.suffix.lower().lstrip("."),
                        "path": path.relative_to(settings.vault_root).as_posix(),
                    }
                )
        return sorted(reports, key=lambda report: report["path"], reverse=True)

    def resolve_report(self, relative_path: str) -> Path:
        path = (settings.vault_root / relative_path).resolve()
        if settings.vault_root.resolve() not in path.parents:
            raise ValueError("Report path escapes vault root")
        return path

