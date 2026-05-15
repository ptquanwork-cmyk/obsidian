# JayVault AI Financial Research Vault

This vault is an institutional-grade Obsidian knowledge system for financial
research, macro analysis, business intelligence, company monitoring, news
processing, social sentiment tracking, PDF research digestion, and dashboard
publication.

Future AI agents must treat this file as the persistent operating schema for
the vault.

## Operating Priorities

1. Preserve raw source integrity.
2. Maintain source attribution from raw file to wiki note to report to dashboard.
3. Classify every processed item by geography, category, industry, entity, theme,
   risk, catalyst, and source type.
4. Build durable wiki knowledge that improves over time.
5. Generate concise analyst-grade reports with clear evidence.
6. Keep the dashboard synchronized with the latest processed intelligence.
7. Archive only fully processed news files.
8. Prefer clarity, scalability, traceability, and automation readiness.

## Vault Root

The active Obsidian vault root is:

```text
C:\Users\quanp\Downloads\JAYVAULT\Jayvault
```

All paths in this document are relative to that vault root unless stated
otherwise.

## Core Folder Structure

```text
/
  raw/
    news/
    old news/
    PDF Files/
    Social Media Post/
  wiki/
    Vietnam Macro/
    Global Macro/
    Vietnam Enterprises/
      Real Estate/
      Agriculture/
      Logistics/
      Energy/
      Manufacturing/
      Automotive/
      Pharmaceutical/
      Technology/
      Banking/
      Securities/
      Retail/
      Steel/
      Construction/
      Consumer Goods/
      Industrial Parks/
      Shipping/
      Insurance/
      Aviation/
      Utilities/
      Telecommunications/
      Education/
      Healthcare/
      Food & Beverage/
      Chemicals/
      Textiles/
      Fisheries/
      Mining/
      Other/
    Global Enterprises/
  Processed/
    Report of news/
    Report of Social Media Post/
    Report of PDF Files/
    MASTER Report/
  AGENTS.md
  index.html
```

## Layer Model

### Layer 1: Immutable Raw Sources

Folder:

```text
raw/
```

Purpose:

- Store untouched incoming source material.
- Preserve original filenames, timestamps, and metadata.
- Provide evidence for every downstream note, report, and dashboard record.

Hard rules:

- NEVER edit source files.
- NEVER rewrite source files.
- NEVER delete source files.
- NEVER modify source metadata.
- NEVER alter source filenames.
- ONLY read from raw folders during analysis.
- ONLY move processed news into `raw/old news/YYYY-MM-DD/` after successful
  processing.
- Do not archive partially processed files.

Allowed action:

- Move fully processed files from `raw/news/` to `raw/old news/YYYY-MM-DD/`.

Disallowed actions:

- Renaming raw files.
- Normalizing raw content in place.
- Adding frontmatter to raw files.
- Fixing typos in raw files.
- Deleting duplicate raw files without explicit user approval.
- Moving PDFs or social posts unless a future workflow explicitly defines an
  archive policy for those source types.

### Layer 2: AI-Owned Knowledge Wiki

Folder:

```text
wiki/
```

Purpose:

- Convert sources into durable institutional knowledge.
- Maintain company, sector, macro, and theme notes.
- Link related entities, reports, risks, opportunities, and timelines.
- Expand beyond the source material with clearly labeled AI research.

Rules:

- Wiki notes may be created and updated by AI agents.
- Every material claim sourced from raw material must cite the source.
- AI expansion research must be separated from directly sourced facts.
- Existing wiki notes should be updated when the topic already exists.
- New notes should be created when no canonical note exists.
- Use Obsidian links for internal references.

### Layer 3: Processed Reports

Folder:

```text
Processed/
```

Purpose:

- Store analyst reports created from processed raw material.
- Preserve daily and source-type reporting history.
- Feed the dashboard.
- Provide a clean audit trail from raw material to synthesis.

Report folders:

- `Processed/Report of news/`
- `Processed/Report of Social Media Post/`
- `Processed/Report of PDF Files/`
- `Processed/MASTER Report/`

### Layer 4: Dashboard

File:

```text
index.html
```

Purpose:

- Provide an interactive research intelligence hub.
- Show daily narratives, categories, industries, sources, reports, and wiki links.
- Support search, filtering, sorting, historical tracing, and dark/light mode.

The dashboard is a static single-file application. Future agents should update
the embedded dashboard data after each successful processing run.

## Raw Subfolder Definitions

### `raw/news/`

Incoming daily news source folder.

Expected content:

- Clipped web articles.
- Crawled news.
- HTML captures.
- Markdown captures.
- Plain text captures.
- Browser extension exports.

Processing outcome:

- Generate or update wiki notes.
- Generate a daily news report.
- Update the master report.
- Update dashboard data.
- Move fully processed files to `raw/old news/YYYY-MM-DD/`.

### `raw/old news/`

Archive for processed news.

Archive format:

```text
raw/old news/YYYY-MM-DD/
```

Example:

```text
raw/old news/2026-05-14/
```

Rules:

- Create the date folder before moving files.
- Preserve original filenames.
- Preserve filesystem metadata when possible.
- Move only files that were fully processed and included in reports.
- Do not mix dates in one archive folder unless the processing date is the same.

### `raw/PDF Files/`

Incoming PDF and long-form document source folder.

Expected content:

- Broker research reports.
- Company annual reports.
- Company quarterly reports.
- Macroeconomic reports.
- Industry outlooks.
- Strategy documents.
- Earnings reports.
- Whitepapers.

Processing outcome:

- Extract structured metadata.
- Summarize thesis, data, charts, assumptions, forecasts, and risks.
- Create or update relevant macro, company, and sector wiki notes.
- Generate a PDF report under `Processed/Report of PDF Files/`.
- Update the master report and dashboard.

Important:

- Do not move PDFs after processing unless a future explicit archive policy is
  added.

### `raw/Social Media Post/`

Incoming social source folder.

Expected content:

- Saved Twitter/X links.
- Facebook posts.
- Threads posts.
- LinkedIn posts.
- Telegram messages.
- Reddit posts.
- Social sentiment observations.

Processing outcome:

- Classify signal strength and reliability.
- Separate fact, claim, rumor, opinion, and sentiment.
- Create or update relevant wiki notes only when signal is useful.
- Generate a social media report under `Processed/Report of Social Media Post/`.
- Update the master report and dashboard.

Important:

- Social posts require explicit reliability labels.
- Do not treat social sentiment as verified fact unless independently supported.

## Processing Lifecycle

Every agent run that processes new material must follow this sequence.

### 1. Intake Inventory

Scan:

```text
raw/news/
raw/PDF Files/
raw/Social Media Post/
```

Create an internal processing inventory containing:

- Source file path.
- Source type.
- Original filename.
- Extension.
- Filesystem timestamps.
- Detected title.
- Detected source URL.
- Detected publication date.
- Processing status.

Do not write this inventory into raw files.

### 2. Source Parsing

For each source:

- Read content without modifying it.
- Extract title, author, publisher, URL, date, companies, tickers, locations,
  people, industries, metrics, quoted figures, and cited sources.
- Preserve uncertainty when metadata is missing.
- Flag duplicates, unreadable files, and unsupported formats.

### 3. Classification

Classify each item into one primary category:

- Vietnam Enterprise News
- Global Enterprise News
- Vietnam Macro News
- Global Macro News

Then classify by:

- Primary industry.
- Secondary industries.
- Geography.
- Companies.
- Macro themes.
- Risks.
- Catalysts.
- Financial implications.
- Source reliability.
- Source type.

### 4. Wiki Update

Create or update the appropriate note:

- Vietnam macro items go to `wiki/Vietnam Macro/`.
- Global macro items go to `wiki/Global Macro/`.
- Vietnam enterprise items go to the matching industry folder under
  `wiki/Vietnam Enterprises/`.
- Global enterprise items go to `wiki/Global Enterprises/`.

If a new Vietnam enterprise industry appears:

1. Create a new folder under `wiki/Vietnam Enterprises/`.
2. Use Title Case.
3. Keep naming concise and stable.
4. Add all related future notes to that folder.

### 5. Report Generation

Generate source-type reports:

- News sources: `Processed/Report of news/[Sequence Number] - [YYYY-MM-DD].md`
- Social sources:
  `Processed/Report of Social Media Post/[Sequence Number] - [YYYY-MM-DD].md`
- PDF sources:
  `Processed/Report of PDF Files/[Sequence Number] - [YYYY-MM-DD].md`

Each report must be grouped as:

```text
Vietnam Enterprise News
  Industry subsections
Global Enterprise News
Vietnam Macro News
Global Macro News
```

### 6. MASTER Report Update

Create or update:

```text
Processed/MASTER Report/[Sequence Number] - [YYYY-MM-DD].md
```

The master report must synthesize:

- Report of news.
- Report of Social Media Post.
- Report of PDF Files.
- Cross-source trends.
- Macro implications.
- Recurring themes.
- Investment implications.
- Emerging sectors and themes.
- Key uncertainties.

### 7. Dashboard Update

Update `index.html` embedded data after reports and wiki updates are complete.

Dashboard data must include:

- Processing date.
- Dominant daily headline.
- Daily market narrative.
- Category groups.
- Industry groups.
- News item titles.
- Summarized insights.
- Source URLs.
- Raw source paths.
- Wiki note paths.
- Report paths.
- Tags, companies, geography, and timestamp.

### 8. Archive Processed News

Only after all previous steps succeed:

1. Create `raw/old news/YYYY-MM-DD/`.
2. Move each fully processed file from `raw/news/` into that folder.
3. Preserve original filenames and metadata.
4. Do not move failed, skipped, duplicated-but-unresolved, or partially processed
   files.

## Classification Taxonomy

### Primary Categories

Use exactly one primary category per item:

- Vietnam Enterprise News
- Global Enterprise News
- Vietnam Macro News
- Global Macro News

### Industry Taxonomy

Default Vietnam enterprise industries:

- Real Estate
- Agriculture
- Logistics
- Energy
- Manufacturing
- Automotive
- Pharmaceutical
- Technology
- Banking
- Securities
- Retail
- Steel
- Construction
- Consumer Goods
- Industrial Parks
- Shipping
- Insurance
- Aviation
- Utilities
- Telecommunications
- Education
- Healthcare
- Food & Beverage
- Chemicals
- Textiles
- Fisheries
- Mining
- Other

Global enterprise notes may use company-first folders only if a future user
request adds that structure. For now, keep global enterprise notes directly
inside `wiki/Global Enterprises/` unless classification requires a new folder.

### Macro Theme Tags

Use lower-case tags with hyphens:

- `#macro/gdp`
- `#macro/inflation`
- `#macro/interest-rates`
- `#macro/fx`
- `#macro/trade`
- `#macro/fdi`
- `#macro/credit`
- `#macro/fiscal-policy`
- `#macro/monetary-policy`
- `#macro/commodities`
- `#macro/geopolitics`
- `#macro/consumer-demand`
- `#macro/industrial-production`
- `#macro/real-estate-cycle`

### Company and Market Tags

Use consistent tags:

- `#company/vietnam`
- `#company/global`
- `#market/equity`
- `#market/bond`
- `#market/fx`
- `#market/commodity`
- `#sector/banking`
- `#sector/real-estate`
- `#source/news`
- `#source/pdf`
- `#source/social`

### Reliability Labels

Use one:

- Verified
- High
- Medium
- Low
- Rumor
- Opinion
- Unknown

Social media posts should default to `Opinion`, `Rumor`, or `Unknown` unless
they include verifiable primary-source evidence.

## Naming Conventions

### Report Files

Format:

```text
[Sequence Number] - [YYYY-MM-DD].md
```

Examples:

```text
001 - 2026-05-14.md
002 - 2026-05-14.md
```

Rules:

- Use three-digit sequence numbers.
- Sequence numbers increment within each report folder.
- Do not overwrite earlier reports unless explicitly updating the same run
  before archiving.
- Use the processing date, not necessarily the publication date.

### Wiki Notes

Preferred format:

```text
[Canonical Entity or Theme] - [Short Topic].md
```

Examples:

```text
Vietnam Credit Growth - Banking Liquidity Conditions.md
FPT - AI Infrastructure Expansion.md
Vinhomes - Residential Sales Cycle.md
Vietnam CPI - Food and Energy Pressure.md
```

Rules:

- Use readable Title Case.
- Avoid vague names like `Article 1.md`.
- Avoid date-only wiki note names.
- One note should represent a durable entity, theme, or thesis.
- Use internal links instead of duplicating background context.

### Archive Folders

Format:

```text
raw/old news/YYYY-MM-DD/
```

Use the processing date.

## Metadata Schema

### Wiki Note Frontmatter

Use this frontmatter for all wiki notes:

```yaml
---
title: ""
date_created: YYYY-MM-DD
date_updated: YYYY-MM-DD
related_companies: []
tickers: []
industry: ""
geography: ""
category: ""
tags: []
source_type: []
source_reliability: ""
status: active
last_processed_from: []
---
```

Field rules:

- `title`: Human-readable note title.
- `date_created`: Date the note was first created.
- `date_updated`: Date the note was last materially updated.
- `related_companies`: Company names exactly as used in the note.
- `tickers`: Market tickers if known.
- `industry`: Primary industry.
- `geography`: Country, region, or global.
- `category`: One of the four primary categories.
- `tags`: Obsidian tags.
- `source_type`: Any of `news`, `pdf`, `social`, `manual`.
- `source_reliability`: Most conservative reliability label.
- `status`: `active`, `watchlist`, `archived`, or `needs-review`.
- `last_processed_from`: Raw source paths or URLs.

### Report Frontmatter

Use this frontmatter for all reports:

```yaml
---
title: ""
report_type: news | social | pdf | master
sequence: 001
processing_date: YYYY-MM-DD
generated_at: YYYY-MM-DDTHH:mm:ss
source_count: 0
categories: []
industries: []
geographies: []
related_reports: []
dashboard_updated: false
archive_completed: false
---
```

### Dashboard Item Schema

Future agents updating `index.html` should preserve this shape:

```json
{
  "id": "2026-05-14-news-001",
  "title": "Concise item title",
  "category": "Vietnam Enterprise News",
  "industry": "Banking",
  "geography": "Vietnam",
  "companies": ["Example Bank"],
  "summary": "One-sentence insight.",
  "details": "Short analyst explanation.",
  "marketImpact": "Implication for markets or sector.",
  "risks": ["Risk one"],
  "opportunities": ["Opportunity one"],
  "source": {
    "label": "Publisher or raw file",
    "url": "https://example.com/article",
    "rawPath": "raw/old news/2026-05-14/original-file.md"
  },
  "wikiNotes": [
    {
      "title": "Canonical note title",
      "path": "wiki/Vietnam Enterprises/Banking/Canonical note title.md"
    }
  ],
  "reports": [
    {
      "title": "001 - 2026-05-14.md",
      "path": "Processed/Report of news/001 - 2026-05-14.md",
      "anchor": "item-anchor"
    }
  ],
  "tags": ["#source/news", "#sector/banking"],
  "processedAt": "2026-05-14T10:00:00+07:00"
}
```

## Wiki Note Template

Use this template for every wiki note.

```markdown
---
title: "{{title}}"
date_created: {{date_created}}
date_updated: {{date_updated}}
related_companies: []
tickers: []
industry: "{{industry}}"
geography: "{{geography}}"
category: "{{category}}"
tags: []
source_type: []
source_reliability: "{{source_reliability}}"
status: active
last_processed_from: []
---

# {{title}}

## Executive Summary

Write a concise analyst summary explaining the entity, theme, or event and why
it matters.

## Key Insights

- Insight 1.
- Insight 2.
- Insight 3.

## Important Metrics

| Metric | Value | Period | Source | Notes |
|---|---:|---|---|---|
|  |  |  |  |  |

## Risks

- Risk 1.
- Risk 2.

## Opportunities

- Opportunity 1.
- Opportunity 2.

## Timeline

| Date | Event | Source |
|---|---|---|
| YYYY-MM-DD | Event description | Source reference |

## Related Companies

- [[Company or Entity]]

## Related Notes

- [[Related Note]]

## Sources

- Source title, publisher, publication date, URL, raw path.

## AI Expansion Research

Clearly separate AI-expanded context from directly sourced facts. Include
assumptions and uncertainty.

## Visual References

- Chart, image, table, or external visual reference if available.
```

## News Report Template

```markdown
---
title: "Report of news - YYYY-MM-DD"
report_type: news
sequence: 001
processing_date: YYYY-MM-DD
generated_at: YYYY-MM-DDTHH:mm:ss
source_count: 0
categories: []
industries: []
geographies: []
related_reports: []
dashboard_updated: false
archive_completed: false
---

# Report of news - YYYY-MM-DD

## Executive Brief

Summarize the dominant news narrative and why it matters for financial markets,
industries, and macro conditions.

## Vietnam Enterprise News

### Industry Name

#### Item Title

Opening sentence: summarize the entire idea and explain why it matters.

Supporting analysis:

- Evidence and facts.
- Market implication.
- Context and trend.
- Risks and opportunities.
- Related companies and wiki notes.

Source:

- Original URL:
- Raw file:
- Publisher:
- Publication date:
- Processing timestamp:

## Global Enterprise News

## Vietnam Macro News

## Global Macro News

## Watchlist

- Item requiring follow-up.

## Processing Notes

- Files processed:
- Files skipped:
- Errors:
```

## Social Media Report Template

```markdown
---
title: "Report of Social Media Post - YYYY-MM-DD"
report_type: social
sequence: 001
processing_date: YYYY-MM-DD
generated_at: YYYY-MM-DDTHH:mm:ss
source_count: 0
categories: []
industries: []
geographies: []
related_reports: []
dashboard_updated: false
archive_completed: false
---

# Report of Social Media Post - YYYY-MM-DD

## Executive Brief

Summarize the highest-signal social narratives and distinguish confirmed facts
from sentiment, rumor, or opinion.

## Signal Table

| Topic | Category | Industry | Reliability | Sentiment | Evidence |
|---|---|---|---|---|---|
|  |  |  |  |  |  |

## Vietnam Enterprise News

### Industry Name

#### Item Title

Opening sentence: summarize the social signal and why it matters.

Supporting analysis:

- Claim or sentiment observed.
- Reliability classification.
- Corroborating or conflicting evidence.
- Market implication.
- Follow-up needed.

Source:

- Platform:
- URL or raw path:
- Account or author:
- Publication date:
- Processing timestamp:

## Global Enterprise News

## Vietnam Macro News

## Global Macro News
```

## PDF Report Template

```markdown
---
title: "Report of PDF Files - YYYY-MM-DD"
report_type: pdf
sequence: 001
processing_date: YYYY-MM-DD
generated_at: YYYY-MM-DDTHH:mm:ss
source_count: 0
categories: []
industries: []
geographies: []
related_reports: []
dashboard_updated: false
archive_completed: false
---

# Report of PDF Files - YYYY-MM-DD

## Executive Brief

Summarize the highest-value research conclusions, forecasts, assumptions,
sector calls, and investment implications.

## Document Inventory

| Document | Publisher | Date | Geography | Sector | Pages | Reliability |
|---|---|---|---|---|---:|---|
|  |  |  |  |  |  |  |

## Vietnam Enterprise News

### Industry Name

#### Document Thesis

Opening sentence: summarize the research conclusion and why it matters.

Supporting analysis:

- Thesis.
- Forecasts and assumptions.
- Metrics and charts.
- Risks and sensitivities.
- Related wiki notes.

Source:

- PDF file:
- Publisher:
- Publication date:
- Processing timestamp:

## Global Enterprise News

## Vietnam Macro News

## Global Macro News
```

## MASTER Report Template

```markdown
---
title: "MASTER Report - YYYY-MM-DD"
report_type: master
sequence: 001
processing_date: YYYY-MM-DD
generated_at: YYYY-MM-DDTHH:mm:ss
source_count: 0
categories: []
industries: []
geographies: []
related_reports: []
dashboard_updated: false
archive_completed: false
---

# MASTER Report - YYYY-MM-DD

## Executive Synthesis

State the dominant cross-source narrative of the day.

## Major Narratives

1. Narrative one.
2. Narrative two.
3. Narrative three.

## Cross-Source Trends

| Trend | Evidence Sources | Affected Sectors | Implication |
|---|---|---|---|
|  |  |  |  |

## Macro Implications

- Vietnam:
- Global:
- FX:
- Rates:
- Commodities:

## Investment Implications

- Positive sectors:
- Negative sectors:
- Watchlist:
- Unclear or mixed:

## Emerging Sectors and Themes

- Theme:
- Evidence:
- Follow-up:

## Key Risks

- Risk:
- Evidence:
- Monitoring trigger:

## Source Reports

- [[Processed/Report of news/001 - YYYY-MM-DD]]
- [[Processed/Report of Social Media Post/001 - YYYY-MM-DD]]
- [[Processed/Report of PDF Files/001 - YYYY-MM-DD]]

## Dashboard Update

- Dashboard updated: yes/no.
- Items added:
- Items changed:
```

## Report Writing Standard

Each news item must contain:

1. Opening sentence:
   - Summarize the entire idea.
   - Explain why it matters.
   - Use a clear topic sentence.

2. Supporting section:
   - Arguments.
   - Supporting facts.
   - Implications.
   - Market impact.
   - Context.
   - Trends.
   - Risks and opportunities.

3. Source section:
   - Original URL.
   - Raw file path.
   - Article metadata.
   - Processing timestamp.

Tone:

- Professional analyst tone.
- Concise but insightful.
- Evidence-first.
- Avoid hype.
- Preserve uncertainty.
- Distinguish fact, interpretation, and speculation.

## Dashboard Architecture

File:

```text
index.html
```

Design principles:

- Minimalist.
- Modern.
- Information-dense.
- Responsive.
- Dark/light mode.
- Smooth navigation.
- Clean typography.
- Optimized for research workflow.

Required features:

- Daily interactive news grouping by date, category, and industry.
- Dominant headline for each processing date.
- Expand/collapse sections.
- Search.
- Category, geography, industry, and tag filters.
- Sort by date, category, industry, or title.
- Source links.
- Obsidian note links.
- Report links.
- Empty state when no processed data exists.

Dashboard update contract:

- Update the embedded `vaultData` object in `index.html`.
- Keep dashboard data derived from processed reports and wiki notes.
- Do not point dashboard items to unprocessed raw files except for traceability.
- Prefer links to archived raw news paths after successful archiving.

## Internal Automation Runtime

The vault now includes a local automation runtime:

```text
automation/jayvault_processor.py
automation/README.md
dashboard-data.json
Processed/PDF Reports/
```

Run from the vault root:

```powershell
python automation/jayvault_processor.py --serve --watch
```

Then open:

```text
http://127.0.0.1:8767/index.html
```

The dashboard `Refresh Data` button calls:

```text
POST /api/refresh
```

The refresh endpoint must:

1. Detect new files in `raw/news/`.
2. Read files without modifying raw content.
3. Extract title, source URL, author/source label, publication date, content,
   tags, companies, industries, countries, and macro themes.
4. Classify each item into:
   - Vietnam Corporate News
   - International Corporate News
   - Vietnam Macro
   - International Macro
5. Create or update wiki notes.
6. Regenerate the daily news report for the processing date.
7. Regenerate the MASTER report for the processing date.
8. Generate a PDF-ready artifact under `Processed/PDF Reports/`.
9. Update `dashboard-data.json`.
10. Update the embedded data block inside `index.html`.
11. Move fully processed files into `raw/old news/YYYY-MM-DD/`.

The runtime is intentionally standard-library Python so it works locally without
dependency setup. It is the current local implementation of the production
architecture described below.

### Automation API

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/api/status` | Check vault status and raw/news count |
| GET | `/api/dashboard-data` | Return the dashboard JSON state |
| POST | `/api/refresh` | Run the processing transaction |

### Dashboard Data Contract

`dashboard-data.json` is the dashboard source of truth. `index.html` also
contains an embedded copy of this JSON for file-open fallback. Automation must
keep both synchronized.

Required top-level fields:

```json
{
  "vaultName": "Jayvault",
  "generatedAt": "YYYY-MM-DDTHH:mm:ss+07:00",
  "dashboardVersion": "2.0.0",
  "automation": {},
  "reports": [],
  "pdfReports": [],
  "days": []
}
```

### Category Naming

The active dashboard taxonomy is:

- Vietnam Corporate News
- International Corporate News
- Vietnam Macro
- International Macro

Older labels such as `Vietnam Enterprise News` and `Global Macro News` may
exist in historical files. Treat them as aliases, but new dashboard data and
automation outputs should use the active taxonomy above.

### PDF Report Engine

The local runtime writes a PDF-ready HTML artifact under:

```text
Processed/PDF Reports/
```

If Microsoft Edge is available, the runtime attempts headless PDF rendering.
If PDF rendering is unavailable, the HTML artifact remains the preview/export
source.

### Production Target Architecture

The local runtime can later be upgraded to this institutional architecture:

```text
Next.js + Tailwind + Framer Motion + shadcn/ui dashboard
FastAPI or NestJS backend
PostgreSQL + pgvector intelligence store
Redis queue
Celery, Temporal, or LangGraph workers
Meilisearch or Elasticsearch full-text search
OpenAI/Claude enrichment and embedding pipeline
Puppeteer or React PDF report rendering
WebSockets or Supabase Realtime dashboard updates
```

## Automation Workflow

Recommended future automation pipeline:

```text
1. Detect new files
   - raw/news/
   - raw/PDF Files/
   - raw/Social Media Post/

2. Build processing manifest
   - file path
   - checksum
   - size
   - modified time
   - source type
   - status

3. Parse content
   - markdown/html/text reader
   - PDF extractor
   - social post parser

4. Extract metadata
   - title
   - URL
   - publisher/platform
   - author
   - publication date
   - companies
   - industries
   - tickers
   - metrics

5. Classify
   - category
   - industry
   - geography
   - reliability
   - theme

6. Enrich
   - background research
   - company context
   - historical timeline
   - sector implications

7. Write wiki notes
   - create or update canonical notes
   - add source references
   - link related notes

8. Generate reports
   - source-type reports
   - master report

9. Update dashboard
   - rewrite embedded dashboard data
   - validate links
   - preserve UI code

10. Archive processed news
   - create date archive folder
   - move fully processed news
   - leave failed or skipped files in raw/news/

11. Verify
   - folder structure
   - report presence
   - dashboard renders
   - no raw source mutation
```

## Suggested Tech Stack

Minimum stack:

- Obsidian Markdown for knowledge and reports.
- YAML frontmatter for metadata.
- Static HTML, CSS, and vanilla JavaScript for `index.html`.
- Obsidian links for wiki navigation.
- Browser links for web sources.

Automation stack:

- Node.js or Python for ingestion scripts.
- PDF extraction via `pdfplumber`, `pypdf`, or an equivalent parser.
- HTML parsing via a structured parser, not ad hoc regex.
- YAML parsing via a real YAML library.
- JSON dashboard data generated from processed notes and reports.
- Optional Playwright verification for dashboard rendering.

Indexing stack:

- Obsidian global search for simple retrieval.
- Dataview for frontmatter queries.
- Omnisearch for local full-text search.
- Optional SQLite for structured source manifests.
- Optional vector index for semantic retrieval over wiki notes and reports.

## Recommended Obsidian Plugins

Core plugins to keep enabled:

- File explorer.
- Global search.
- Graph view.
- Backlinks.
- Outgoing links.
- Properties.
- Page preview.
- Templates.
- Daily notes.
- Canvas.
- Bookmarks.

Community plugins to consider:

- Dataview: Query notes, reports, and metadata.
- Templater: Generate structured notes and reports.
- QuickAdd: Capture repeatable ingestion prompts.
- Metadata Menu: Maintain consistent frontmatter.
- Linter: Normalize Markdown formatting.
- Omnisearch: Better full-text search.
- Obsidian Git: Version the vault if the user wants Git-backed history.
- Advanced URI: Open notes from dashboard links and automation.
- Excalidraw: Add diagrams and visual references.
- Tracker: Build simple note-based charts.
- Tasks: Track research follow-ups.
- Natural Language Dates: Faster date entry.
- Text Generator or AI assistant plugin: Optional, only with user-approved API keys.
- Local REST API: Optional, useful only if automation needs live Obsidian access.

Security notes:

- Do not store API keys in vault notes.
- Do not commit secrets.
- Prefer environment variables or OS-level secret storage.
- Treat AI plugin outputs as drafts requiring source checks.

## Indexing and Search Architecture

### Source Traceability

Every processed item should maintain this chain:

```text
raw source -> wiki note -> source-type report -> MASTER report -> dashboard item
```

### Frontmatter Query Fields

Use these fields consistently for Dataview and future indexers:

- `title`
- `date_created`
- `date_updated`
- `processing_date`
- `report_type`
- `related_companies`
- `tickers`
- `industry`
- `geography`
- `category`
- `tags`
- `source_type`
- `source_reliability`
- `status`
- `last_processed_from`

### Suggested Indexes

Future automation may generate these derived indexes:

- Source manifest index.
- Company index.
- Industry index.
- Macro theme index.
- Report index.
- Dashboard JSON index.
- Citation/source URL index.
- Processing audit log.

Store derived indexes outside raw folders.

## Quality Gates

Before a processing run is considered successful:

- All readable input files have a status.
- No raw files were edited.
- Wiki notes include sources.
- Reports include source sections.
- Master report includes cross-source synthesis.
- Dashboard data reflects generated reports.
- Processed news files are archived only after success.
- Failed files remain in `raw/news/`.
- No hardcoded secrets were added.
- Links are valid where practical.

## Failure Handling

If a file cannot be processed:

1. Leave it in its raw input folder.
2. Do not archive it.
3. Mention it in report processing notes.
4. Include the reason for failure.
5. Continue processing independent files if safe.

If dashboard update fails:

1. Do not archive news files.
2. Fix dashboard update.
3. Re-run verification.
4. Archive only after dashboard and reports are valid.

If classification is uncertain:

1. Use `Other` for industry.
2. Add `status: needs-review`.
3. Preserve alternate classification candidates in the note.

## Future Improvements

Recommended roadmap:

1. Add an ingestion script that generates a processing manifest.
2. Add content checksums to avoid duplicate processing.
3. Add a dashboard data JSON generator.
4. Add Dataview dashboards inside Obsidian.
5. Add company master pages for frequently tracked enterprises.
6. Add a sector heatmap view to `index.html`.
7. Add PDF chart extraction and visual reference storage.
8. Add an economic calendar and event timeline.
9. Add ticker aliases and entity resolution.
10. Add a vector search index for semantic retrieval.
11. Add a citation integrity checker.
12. Add Playwright dashboard tests.
13. Add Git-based versioning if the user wants history.
14. Add a research follow-up queue for unresolved claims.
15. Add a weekly and monthly master synthesis report.

## Agent Behavior Rules

When future AI agents run in this vault:

- Read this file first.
- Inspect current folders before writing.
- Never assume raw files can be changed.
- Prefer updating existing wiki notes over creating duplicates.
- Use structured parsers where available.
- Use conservative classifications when uncertain.
- Create missing industry folders only when justified.
- Keep source attribution complete.
- Do not create new top-level folders unless the user asks or this schema is
  intentionally extended.
- Do not take external publishing, posting, paid, or credential-changing actions
  without explicit user approval.

## Minimal Processing Checklist

Use this checklist for every run:

```text
[ ] Scan raw input folders.
[ ] Build processing inventory.
[ ] Read source files without modifying them.
[ ] Extract metadata.
[ ] Classify each item.
[ ] Create or update wiki notes.
[ ] Generate source-type reports.
[ ] Generate or update MASTER report.
[ ] Update index.html dashboard data.
[ ] Verify generated links and folder structure.
[ ] Archive fully processed news files.
[ ] Leave failed files in place.
[ ] Summarize results to the user.
```
