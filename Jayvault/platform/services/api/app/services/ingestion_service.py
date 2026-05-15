from __future__ import annotations

from datetime import datetime

from app.agents.graph import intelligence_graph
from app.services.obsidian_service import ObsidianVaultService


class IngestionService:
    def __init__(self, vault: ObsidianVaultService | None = None) -> None:
        self.vault = vault or ObsidianVaultService()

    async def refresh_news(self, force_reprocess: bool = False) -> dict:
        files = self.vault.raw_news_files()
        processed = []
        errors = []

        for path in files:
            try:
                content = path.read_text(encoding="utf-8-sig")
                result = intelligence_graph.invoke(
                    {
                        "raw_path": str(path),
                        "source_type": "news",
                        "metadata": {"title": path.stem, "checksum": self.vault.checksum(path)},
                        "content": content,
                    }
                )
                processed.append({"path": str(path), "result": result})
            except Exception as exc:  # noqa: BLE001 - preserve per-file failure
                errors.append({"path": str(path), "error": str(exc)})

        return {
            "processed_count": len(processed),
            "skipped_count": 0,
            "failed_count": len(errors),
            "processed": [item["path"] for item in processed],
            "skipped": [],
            "errors": errors,
            "generated_at": datetime.now().astimezone().isoformat(),
        }

