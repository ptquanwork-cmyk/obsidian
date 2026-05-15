# JayVault Intelligence Operating System Architecture

## Executive Engineering Decision

JayVault becomes a production-grade intelligence platform with Obsidian as the
immutable source and knowledge-writing surface, while the platform monorepo owns
API, orchestration, workers, dashboard, database, realtime, search, and
deployment.

Selected implementation stack:

| Layer | Decision |
|---|---|
| Frontend | Next.js on Vercel |
| Backend API | FastAPI + Python on Railway |
| ORM | SQLAlchemy 2 async |
| Migrations | Alembic |
| Database | Railway PostgreSQL + pgvector |
| Queue | Railway Redis |
| Worker | Celery worker on Railway |
| Visual Orchestration | n8n |
| Agent Orchestration | LangGraph |
| PDF | Headless browser renderer |
| Search | PostgreSQL full text for MVP, pgvector for semantic search |
| Realtime | FastAPI WebSocket events |

This document is implementation guidance, not passive summary.

## Repository Structure

```text
platform/
  apps/
    dashboard/                 # Next.js dashboard deployed to Vercel
  services/
    api/                       # FastAPI API deployed to Railway
      app/
        api/routes/            # HTTP + websocket route modules
        agents/                # LangGraph graph, nodes, prompts, state
        core/                  # events, celery app, cross-cutting infra
        db/                    # SQLAlchemy models/session
        schemas/               # Pydantic request/response models
        services/              # domain services
      alembic/                 # database migrations
  workers/
    processor/                 # Celery worker service
  workflows/
    n8n/                       # n8n workflow exports
  infra/
    railway/                   # Railway service configs
    vercel/                    # Vercel deployment notes
    github-actions/            # CI pipeline
  docs/
    ARCHITECTURE.md
```

The current Obsidian vault remains at the parent folder:

```text
raw/
wiki/
Processed/
dashboard-data.json
index.html
```

## System Architecture

```mermaid
flowchart LR
  clipper["Obsidian Web Clipper"] --> raw["raw/news"]
  raw --> api["FastAPI API"]
  raw --> watcher["Celery / Watcher Worker"]
  n8n["n8n Schedule/Webhook"] --> api
  api --> redis["Redis Queue"]
  redis --> worker["Celery Worker"]
  worker --> graph["LangGraph Agents"]
  graph --> pg["PostgreSQL + pgvector"]
  graph --> wiki["Obsidian wiki/"]
  graph --> reports["Processed Reports"]
  reports --> pdf["PDF Reports"]
  graph --> dashboardData["dashboard-data.json"]
  pg --> api
  api --> ws["WebSocket Events"]
  api --> next["Next.js Dashboard"]
  dashboardData --> next
  next --> user["Research Operator"]
```

## Core Processing Flow

```text
1. Detect new raw/news files
2. Build source manifest with checksum
3. Parse frontmatter/body
4. Extract title, URL, source, published date, tags, entities
5. Classify category/geography/industry/company/macro topic
6. Summarize into institutional report format
7. Enrich wiki note
8. Persist source, item, entities, themes, embeddings
9. Generate daily report
10. Generate MASTER report
11. Render PDF
12. Sync dashboard data
13. Emit WebSocket event
14. Archive processed source to raw/old news/YYYY-MM-DD
```

Raw files are never edited. Archiving is a move-only operation after successful
processing.

## Database Schema

### Tables

| Table | Purpose |
|---|---|
| `sources` | Raw files and external source metadata |
| `industries` | Canonical industry taxonomy |
| `entities` | Companies, people, countries, institutions |
| `themes` | Macro themes, sector themes, catalyst tags |
| `intelligence_items` | Classified market intelligence nodes |
| `item_entities` | Many-to-many item/entity relationship |
| `item_themes` | Many-to-many item/theme relationship |
| `reports` | Markdown/PDF report artifacts |
| `wiki_notes` | Obsidian wiki note registry |
| `embeddings` | pgvector semantic embeddings |

### Relationships

```mermaid
erDiagram
  sources ||--o{ intelligence_items : produces
  industries ||--o{ intelligence_items : classifies
  intelligence_items ||--o{ item_entities : mentions
  entities ||--o{ item_entities : linked_to
  intelligence_items ||--o{ item_themes : tagged
  themes ||--o{ item_themes : groups
  reports ||--o{ intelligence_items : summarizes
  wiki_notes ||--o{ intelligence_items : contextualizes
  embeddings ||--|| intelligence_items : embeds
```

### Indexing Strategy

MVP:

- B-tree indexes on `sources.status`, `intelligence_items.date`,
  `intelligence_items.category`, `reports.date`.
- Trigram indexes on `sources.title` and `intelligence_items.summary`.

Scale:

- `ivfflat` cosine index on `embeddings.embedding`.
- Materialized daily dashboard projection.
- Entity alias normalized search index.
- Optional Meilisearch/Elasticsearch for high-volume text search.

## Backend API Design

Base path:

```text
/api/v1
```

### Ingestion

| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/ingest/refresh` | Synchronous refresh for dashboard button |
| POST | `/ingest/refresh-async` | Queue refresh job |
| GET | `/ingest/manifest` | Future source manifest view |

Request:

```json
{
  "source_type": "news",
  "force_reprocess": false
}
```

Response:

```json
{
  "success": true,
  "data": {
    "job_id": null,
    "processed_count": 3,
    "skipped_count": 0,
    "failed_count": 0,
    "processed": ["raw/news/a.md"],
    "skipped": [],
    "errors": []
  }
}
```

### Dashboard

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/dashboard` | Typed dashboard data |
| GET | `/dashboard/raw` | Raw JSON projection |

### Reports

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/reports` | List Markdown/PDF artifacts |
| POST | `/reports/pdf` | Future PDF regeneration |
| GET | `/reports/{id}` | Future report detail |

### Search

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/search?q=` | MVP text search |
| POST | `/search/semantic` | Future vector search |

### Realtime

WebSocket:

```text
/ws/intelligence
```

Events:

```json
{ "type": "source.detected", "payload": { "path": "raw/news/file.md" } }
{ "type": "report.generated", "payload": { "path": "Processed/..." } }
{ "type": "dashboard.synced", "payload": { "date": "2026-05-15" } }
{ "type": "pipeline.failed", "payload": { "source": "...", "error": "..." } }
```

## AI Agent Architecture

LangGraph owns deterministic agent execution.

```mermaid
flowchart TD
  intake["Ingestion Agent"] --> classify["Classification Agent"]
  classify --> summarize["Summarization Agent"]
  summarize --> wiki["Wiki Enrichment Agent"]
  wiki --> report["Report Generation Agent"]
  report --> pdf["PDF Generation Agent"]
  pdf --> dashboard["Dashboard Sync Agent"]
  dashboard --> qa["QA Agent"]
  qa --> archive["Archive Agent"]
```

### Agent Contracts

| Agent | Input | Output |
|---|---|---|
| Ingestion Agent | Raw file path/content | metadata, content, checksum |
| Classification Agent | metadata/content | category, industry, companies, geography, themes |
| Summarization Agent | classified item | thesis, supporting points, implications |
| Wiki Agent | item + source | Obsidian wiki note path/content |
| Report Agent | daily item batch | Markdown reports |
| PDF Agent | report path | PDF path |
| Dashboard Agent | reports + items | dashboard projection |
| QA Agent | all artifacts | pass/fail, archive eligibility |

## Automation Pipeline

MVP event loop:

- n8n schedule trigger every 5 minutes calls FastAPI refresh.
- Dashboard refresh button calls FastAPI refresh.
- FastAPI can run synchronous refresh for local/small batch.
- Worker handles async refresh for scale.

Production event loop:

```text
File detected -> enqueue source.detected -> worker parse ->
agent graph -> DB transaction -> artifact writer -> dashboard projection ->
WebSocket broadcast -> archive source
```

Retry model:

- Parse failures: 3 retries with backoff.
- AI failures: retry by stage with stored intermediate state.
- PDF failures: report remains valid; PDF job retries separately.
- Archive failures: dashboard/report remain pending archive until resolved.

Queue design:

| Queue | Purpose |
|---|---|
| `ingestion` | Source parsing and manifest creation |
| `classification` | AI classification |
| `reporting` | Markdown + master reports |
| `pdf` | PDF rendering |
| `search` | Embedding and search-index sync |

## Obsidian Integration Strategy

### Folder Watch

Watch:

```text
raw/news
raw/PDF Files
raw/Social Media Post
```

MVP uses n8n polling and dashboard-triggered refresh. Later use watchdog or
OS-native events.

### Immutable Raw Policy

Allowed:

- Read raw source.
- Compute checksum.
- Move fully processed news to archive.

Forbidden:

- Editing raw content.
- Renaming raw files.
- Adding metadata to raw files.
- Deleting raw files.

### Wiki Sync

The wiki layer is AI-owned:

- Create/update canonical notes.
- Preserve citations.
- Link reports, sources, companies, industries, and themes.
- Update Dataview-compatible frontmatter.

## Dashboard System Design

The dashboard is a research terminal, not a marketing site.

### Information Hierarchy

1. Market thesis of the day.
2. Intelligence node count, reports, companies, themes.
3. Daily grouped intelligence by category and industry.
4. Report center with PDF artifacts.
5. Semantic search.
6. Knowledge graph.
7. Pipeline health.

### Component Tree

```text
AppShell
  Navigation
  HeroMetrics
  DailyIntelligence
    CategoryGroup
      IndustryGroup
        IntelligenceNode
  ReportCenter
    ReportCard
    PdfViewerPanel
  SearchPanel
  KnowledgeGraphPanel
  PipelineStatus
```

### Design System

Inspired by Soulslab direction, adapted for institutional intelligence:

- Dark cinematic base.
- Large typographic hero.
- Thin borders and numbered sections.
- Glass panels for data modules.
- Gold/mint accents.
- Responsive desktop-first layout.
- Smooth enter transitions via Framer Motion.
- No decorative clutter; every panel answers an operator question.

## Deployment Architecture

### Vercel

Project:

```text
Root Directory: platform/apps/dashboard
Framework: Next.js
Build Command: npm run build
Output Directory: .next
```

Environment:

```text
NEXT_PUBLIC_API_BASE_URL=https://<railway-api>
NEXT_PUBLIC_WS_URL=wss://<railway-api>/ws/intelligence
```

### Railway

Services:

- `api`: Dockerfile at `platform/services/api/Dockerfile`
- `worker`: Dockerfile at `platform/workers/processor/Dockerfile`
- `postgres`: Railway managed PostgreSQL
- `redis`: Railway managed Redis
- optional `n8n`: Railway n8n service or n8n Cloud

Railway notes:

- Railway injects `PORT`; API binds to `$PORT`.
- Railway uses Dockerfile when present.
- Health check path is `/health`.

### CI/CD

GitHub Actions:

- API: install, ruff, compile.
- Dashboard: install, typecheck, build.
- Production deployment handled by Vercel/Railway Git integration.

## Security Model

- Secrets only in platform environment variables.
- No AI API keys in Obsidian notes.
- CORS allowlist per environment.
- Raw files immutable.
- Error responses use stable envelope and avoid secret leakage.
- Future auth: operator login + API token for n8n webhooks.
- Rate-limit refresh endpoints in public production.

## Implementation Roadmap

### MVP

1. Keep local Obsidian vault as file source.
2. Run FastAPI refresh endpoint.
3. Parse Markdown news captures.
4. Persist dashboard projection.
5. Generate reports and PDFs.
6. Deploy dashboard on Vercel.
7. Deploy API and worker on Railway.

### Phase 1

1. Replace heuristic classifier with LangGraph LLM calls.
2. Persist sources/items/entities/themes in PostgreSQL.
3. Add pgvector embeddings.
4. Add worker queue and retry tracking.
5. Add WebSocket dashboard events.

### Phase 2

1. Add PDF/social ingestion.
2. Add Meilisearch or Elasticsearch.
3. Add entity resolution and ticker mapping.
4. Add report version history.
5. Add role-based auth.

### Phase 3

1. Scale workers by queue.
2. Split PDF renderer service.
3. Add Temporal for durable workflows if pipeline complexity grows.
4. Add observability dashboard and SLA alerts.
5. Add multi-vault/multi-user tenancy.

## First MVP Recommendation

Ship the smallest production-quality vertical slice:

```text
raw/news markdown file
  -> FastAPI refresh
  -> LangGraph classification/summarization
  -> PostgreSQL persistence
  -> Obsidian wiki/report writes
  -> PDF artifact
  -> Next.js dashboard refresh
```

Do not start with Kubernetes. Use Vercel + Railway until ingestion volume,
worker concurrency, or compliance requirements justify Kubernetes.

## Source Notes

Vercel documentation was checked for monorepo project settings, build command,
output directory, Vercel CLI/dev workflow, and environment variables.

Railway official docs were checked for FastAPI deployment, Dockerfile detection,
PostgreSQL/Redis services, `$PORT`, and healthcheck behavior.

