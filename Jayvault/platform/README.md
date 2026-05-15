# JayVault Intelligence Platform

Production-grade scaffold for turning the Obsidian vault into an AI-powered
market intelligence operating system.

Chosen stack:

- Frontend: Next.js, Tailwind CSS, Framer Motion, TanStack Query, Zustand
- Backend: FastAPI, SQLAlchemy 2, Alembic, PostgreSQL, pgvector
- Workers: Celery, Redis
- AI orchestration: LangGraph agents, n8n visual workflow trigger layer
- PDF: Playwright/Puppeteer-compatible browser renderer
- Search: PostgreSQL full text for MVP, pgvector semantic search for scale
- Deployment: Vercel for dashboard, Railway for API, workers, Postgres, Redis

## Local Development

```powershell
cd C:\Users\quanp\Downloads\JAYVAULT\Jayvault\platform
docker compose up --build
```

Services:

- Dashboard: `http://localhost:3000`
- API: `http://localhost:8000`
- API docs: `http://localhost:8000/docs`
- n8n: `http://localhost:5678`

## Production Deployment Shape

- `apps/dashboard` -> Vercel project root
- `services/api` -> Railway web service
- `workers/processor` -> Railway worker service
- Railway managed services: PostgreSQL with pgvector, Redis
- Optional n8n: Railway service or n8n Cloud

## Important Paths

The platform treats the existing Obsidian vault as the source-of-truth file
surface. Raw source material remains immutable.

```text
../raw/news
../raw/old news/YYYY-MM-DD
../wiki
../Processed
../dashboard-data.json
```

