FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
ENV PYTHONPATH=/app:/services/api

WORKDIR /app

RUN useradd -r -u 1001 appuser
RUN pip install --no-cache-dir uv

COPY pyproject.toml ./
RUN uv pip install --system --no-cache .

COPY worker.py ./worker.py

USER appuser

CMD ["celery", "-A", "worker.celery_app", "worker", "--loglevel=INFO", "--concurrency=2"]

