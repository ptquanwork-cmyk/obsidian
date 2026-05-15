"""initial JayVault intelligence schema

Revision ID: 0001_initial
Revises:
Create Date: 2026-05-15
"""

from __future__ import annotations

from alembic import op
import sqlalchemy as sa
from pgvector.sqlalchemy import Vector

revision = "0001_initial"
down_revision = None
branch_labels = None
depends_on = None


def up() -> None:
    op.execute("CREATE EXTENSION IF NOT EXISTS vector")
    op.execute("CREATE EXTENSION IF NOT EXISTS pg_trgm")

    op.create_table(
        "sources",
        sa.Column("id", sa.Uuid(), primary_key=True),
        sa.Column("source_type", sa.String(length=32), nullable=False),
        sa.Column("raw_path", sa.Text(), nullable=False, unique=True),
        sa.Column("archive_path", sa.Text(), nullable=True),
        sa.Column("url", sa.Text(), nullable=True),
        sa.Column("title", sa.Text(), nullable=False),
        sa.Column("author", sa.Text(), nullable=True),
        sa.Column("published_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("checksum", sa.String(length=128), nullable=False, unique=True),
        sa.Column("status", sa.String(length=32), nullable=False, server_default="pending"),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False),
        sa.Column("processed_at", sa.DateTime(timezone=True), nullable=True),
    )

    op.create_table(
        "industries",
        sa.Column("id", sa.Uuid(), primary_key=True),
        sa.Column("name", sa.String(length=160), nullable=False, unique=True),
        sa.Column("parent_id", sa.Uuid(), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False),
    )

    op.create_table(
        "entities",
        sa.Column("id", sa.Uuid(), primary_key=True),
        sa.Column("name", sa.String(length=240), nullable=False),
        sa.Column("entity_type", sa.String(length=48), nullable=False),
        sa.Column("country", sa.String(length=80), nullable=True),
        sa.Column("ticker", sa.String(length=40), nullable=True),
        sa.Column("aliases", sa.JSON(), nullable=False, server_default="[]"),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False),
        sa.UniqueConstraint("name", "entity_type", name="uq_entities_name_type"),
    )

    op.create_table(
        "themes",
        sa.Column("id", sa.Uuid(), primary_key=True),
        sa.Column("name", sa.String(length=180), nullable=False, unique=True),
        sa.Column("tag", sa.String(length=180), nullable=False, unique=True),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False),
    )

    op.create_table(
        "intelligence_items",
        sa.Column("id", sa.Uuid(), primary_key=True),
        sa.Column("source_id", sa.Uuid(), sa.ForeignKey("sources.id"), nullable=False),
        sa.Column("industry_id", sa.Uuid(), sa.ForeignKey("industries.id"), nullable=True),
        sa.Column("date", sa.Date(), nullable=False),
        sa.Column("category", sa.String(length=64), nullable=False),
        sa.Column("geography", sa.String(length=120), nullable=False),
        sa.Column("title", sa.Text(), nullable=False),
        sa.Column("thesis", sa.Text(), nullable=False),
        sa.Column("summary", sa.Text(), nullable=False),
        sa.Column("details", sa.Text(), nullable=False),
        sa.Column("market_impact", sa.Text(), nullable=True),
        sa.Column("risks", sa.JSON(), nullable=False, server_default="[]"),
        sa.Column("opportunities", sa.JSON(), nullable=False, server_default="[]"),
        sa.Column("reliability", sa.String(length=32), nullable=False, server_default="Unknown"),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False),
    )

    op.create_table(
        "reports",
        sa.Column("id", sa.Uuid(), primary_key=True),
        sa.Column("report_type", sa.String(length=32), nullable=False),
        sa.Column("date", sa.Date(), nullable=False),
        sa.Column("sequence", sa.Integer(), nullable=False),
        sa.Column("markdown_path", sa.Text(), nullable=False),
        sa.Column("pdf_path", sa.Text(), nullable=True),
        sa.Column("generated_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False),
        sa.UniqueConstraint("report_type", "date", "sequence", name="uq_reports_type_date_sequence"),
    )

    op.create_table(
        "wiki_notes",
        sa.Column("id", sa.Uuid(), primary_key=True),
        sa.Column("title", sa.Text(), nullable=False),
        sa.Column("path", sa.Text(), nullable=False, unique=True),
        sa.Column("category", sa.String(length=64), nullable=False),
        sa.Column("industry", sa.String(length=160), nullable=True),
        sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False),
    )

    op.create_table(
        "item_entities",
        sa.Column("item_id", sa.Uuid(), sa.ForeignKey("intelligence_items.id", ondelete="CASCADE"), primary_key=True),
        sa.Column("entity_id", sa.Uuid(), sa.ForeignKey("entities.id", ondelete="CASCADE"), primary_key=True),
        sa.Column("relation_type", sa.String(length=64), nullable=False, server_default="mentioned"),
    )

    op.create_table(
        "item_themes",
        sa.Column("item_id", sa.Uuid(), sa.ForeignKey("intelligence_items.id", ondelete="CASCADE"), primary_key=True),
        sa.Column("theme_id", sa.Uuid(), sa.ForeignKey("themes.id", ondelete="CASCADE"), primary_key=True),
    )

    op.create_table(
        "embeddings",
        sa.Column("id", sa.Uuid(), primary_key=True),
        sa.Column("object_type", sa.String(length=48), nullable=False),
        sa.Column("object_id", sa.Uuid(), nullable=False),
        sa.Column("embedding", Vector(3072), nullable=False),
        sa.Column("model", sa.String(length=120), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False),
    )

    op.create_index("ix_sources_status", "sources", ["status"])
    op.create_index("ix_intelligence_items_date", "intelligence_items", ["date"])
    op.create_index("ix_intelligence_items_category", "intelligence_items", ["category"])
    op.create_index("ix_reports_date", "reports", ["date"])
    op.execute("CREATE INDEX ix_sources_title_trgm ON sources USING gin (title gin_trgm_ops)")
    op.execute("CREATE INDEX ix_intelligence_summary_trgm ON intelligence_items USING gin (summary gin_trgm_ops)")
    op.execute("CREATE INDEX ix_embeddings_vector ON embeddings USING ivfflat (embedding vector_cosine_ops) WITH (lists = 100)")


def down() -> None:
    op.drop_index("ix_embeddings_vector", table_name="embeddings")
    op.drop_index("ix_intelligence_summary_trgm", table_name="intelligence_items")
    op.drop_index("ix_sources_title_trgm", table_name="sources")
    op.drop_index("ix_reports_date", table_name="reports")
    op.drop_index("ix_intelligence_items_category", table_name="intelligence_items")
    op.drop_index("ix_intelligence_items_date", table_name="intelligence_items")
    op.drop_index("ix_sources_status", table_name="sources")
    op.drop_table("embeddings")
    op.drop_table("item_themes")
    op.drop_table("item_entities")
    op.drop_table("wiki_notes")
    op.drop_table("reports")
    op.drop_table("intelligence_items")
    op.drop_table("themes")
    op.drop_table("entities")
    op.drop_table("industries")
    op.drop_table("sources")

