from __future__ import annotations

from app.services.dashboard_service import DashboardService


class SearchService:
    def __init__(self, dashboard: DashboardService | None = None) -> None:
        self.dashboard = dashboard or DashboardService()

    def semantic_placeholder(self, query: str) -> list[dict]:
        data = self.dashboard.load()
        items = []
        for day in data.get("days", []):
            for category in day.get("categories", []):
                for industry in category.get("industries", []):
                    for item in industry.get("items", []):
                        haystack = " ".join(
                            [
                                item.get("title", ""),
                                item.get("summary", ""),
                                item.get("details", ""),
                                " ".join(item.get("companies", [])),
                                " ".join(item.get("themes", [])),
                            ]
                        ).lower()
                        if query.lower() in haystack:
                            items.append(item)
        return items

