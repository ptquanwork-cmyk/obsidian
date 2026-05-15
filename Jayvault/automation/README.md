# JayVault Internal Automation Runtime

This folder contains the local automation layer for the Obsidian intelligence
workflow. It turns new files in `raw/news` into wiki notes, daily reports,
master reports, dashboard data, and archive movements.

## Quick Start

From the vault root:

```powershell
python automation/jayvault_processor.py --serve --watch
```

Then open:

```text
http://127.0.0.1:8767/index.html
```

When you add new Obsidian Web Clipper files into `raw/news`, either:

- let `--watch` process them automatically, or
- click `Refresh Data` on the dashboard.

## Local API

Base URL:

```text
http://127.0.0.1:8767
```

Endpoints:

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/api/status` | Returns vault status and raw/news file count |
| GET | `/api/dashboard-data` | Returns `dashboard-data.json` |
| POST | `/api/refresh` | Runs the full processing transaction |

## Processing Transaction

```text
raw/news file
  -> parse frontmatter and article body
  -> extract source URL, title, date, tags, companies, themes
  -> classify category, geography, and industry
  -> create or update wiki note
  -> update daily news report
  -> update MASTER report
  -> update dashboard-data.json
  -> update embedded data inside index.html
  -> generate PDF-ready report artifact
  -> move processed file to raw/old news/YYYY-MM-DD/
```

The raw file is never edited. It is only moved after generated outputs are
written successfully.

## Production Architecture Target

The current implementation is a local single-process runtime. The production
target from `intelligence_workflow_prompts.md` is:

```text
Next.js dashboard
  -> FastAPI/NestJS backend
  -> Redis queue
  -> Celery/Temporal workers
  -> PostgreSQL + pgvector
  -> Meilisearch/Elasticsearch
  -> LangGraph agent orchestration
  -> Puppeteer/React PDF report rendering
  -> WebSocket/Supabase realtime updates
```

## Database Schema Target

Suggested relational schema:

```sql
sources(id, source_type, raw_path, archive_path, url, title, author, published_at, processed_at, checksum, status)
entities(id, name, entity_type, country, ticker, aliases)
industries(id, name, parent_id)
themes(id, name, tag)
intelligence_items(id, source_id, date, category, industry_id, geography, thesis, summary, details, market_impact, reliability)
item_entities(item_id, entity_id, relation_type)
item_themes(item_id, theme_id)
reports(id, report_type, date, sequence, markdown_path, pdf_path, generated_at)
wiki_notes(id, title, path, category, industry, updated_at)
embeddings(id, object_type, object_id, embedding, model, created_at)
```

## AI Agent Roles

Future LangGraph roles:

- Intake Agent: reads raw source and extracts metadata.
- Classifier Agent: assigns category, geography, industry, companies, themes.
- Research Agent: enriches context and checks source attribution.
- Wiki Agent: updates canonical notes.
- Report Agent: writes analyst reports.
- Dashboard Agent: updates JSON and UI projections.
- QA Agent: verifies links, raw immutability, and archive eligibility.

## Security Model

- Raw files are read-only inputs.
- No API keys are stored in the vault.
- The local server binds to `127.0.0.1` by default.
- External posting, publishing, or credential-changing actions require explicit
  user approval.

