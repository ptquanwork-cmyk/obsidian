from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from app.config import settings


class DashboardService:
    def load(self) -> dict[str, Any]:
        path = settings.resolved_dashboard_data_path
        if not path.exists():
            return {
                "vaultName": "Jayvault",
                "generatedAt": "",
                "dashboardVersion": "2.0.0",
                "automation": {},
                "reports": [],
                "pdfReports": [],
                "days": [],
            }
        return json.loads(path.read_text(encoding="utf-8"))

    def save(self, data: dict[str, Any]) -> None:
        path = settings.resolved_dashboard_data_path
        path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")

    def report_paths(self) -> list[dict[str, Any]]:
        data = self.load()
        return list(data.get("reports", [])) + list(data.get("pdfReports", []))

