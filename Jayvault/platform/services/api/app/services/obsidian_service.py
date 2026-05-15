from __future__ import annotations

import hashlib
from pathlib import Path

from app.config import settings


class ObsidianVaultService:
    def raw_news_files(self) -> list[Path]:
        root = settings.resolved_raw_news_path
        root.mkdir(parents=True, exist_ok=True)
        return sorted(path for path in root.iterdir() if path.is_file())

    def checksum(self, path: Path) -> str:
        digest = hashlib.sha256()
        with path.open("rb") as file:
            for chunk in iter(lambda: file.read(1024 * 1024), b""):
                digest.update(chunk)
        return digest.hexdigest()

    def archive_path_for(self, path: Path, processing_date: str) -> Path:
        return settings.resolved_raw_archive_path / processing_date / path.name

    def assert_inside_vault(self, path: Path) -> None:
        resolved = path.resolve()
        vault = settings.vault_root.resolve()
        if vault not in resolved.parents and resolved != vault:
            raise ValueError(f"Refusing to touch path outside vault: {resolved}")

