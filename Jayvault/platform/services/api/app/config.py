from __future__ import annotations

from pathlib import Path

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    app_env: str = "development"
    api_title: str = "JayVault Intelligence API"
    api_version: str = "0.1.0"
    log_level: str = "info"

    database_url: str = "postgresql+asyncpg://jayvault:jayvault@localhost:5432/jayvault"
    sync_database_url: str = "postgresql://jayvault:jayvault@localhost:5432/jayvault"
    redis_url: str = "redis://localhost:6379/0"
    cors_origins: list[str] = Field(default_factory=lambda: ["http://localhost:3000"])

    vault_root: Path = Path("../../..").resolve()
    raw_news_path: Path = Path("raw/news")
    raw_archive_path: Path = Path("raw/old news")
    wiki_path: Path = Path("wiki")
    processed_path: Path = Path("Processed")
    dashboard_data_path: Path = Path("dashboard-data.json")

    openai_api_key: str | None = None
    anthropic_api_key: str | None = None
    embedding_model: str = "text-embedding-3-large"
    summary_model: str = "gpt-4.1"

    public_api_base_url: str = "http://localhost:8000"

    @property
    def resolved_raw_news_path(self) -> Path:
        return self._resolve(self.raw_news_path)

    @property
    def resolved_raw_archive_path(self) -> Path:
        return self._resolve(self.raw_archive_path)

    @property
    def resolved_wiki_path(self) -> Path:
        return self._resolve(self.wiki_path)

    @property
    def resolved_processed_path(self) -> Path:
        return self._resolve(self.processed_path)

    @property
    def resolved_dashboard_data_path(self) -> Path:
        return self._resolve(self.dashboard_data_path)

    def _resolve(self, path: Path) -> Path:
        if path.is_absolute():
            return path
        return (self.vault_root / path).resolve()


settings = Settings()

