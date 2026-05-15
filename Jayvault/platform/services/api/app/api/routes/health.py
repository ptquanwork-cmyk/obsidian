from __future__ import annotations

from fastapi import APIRouter

router = APIRouter()


@router.get("/health")
async def health() -> dict[str, str]:
    return {"status": "ok"}


@router.get("/health/detailed")
async def detailed_health() -> dict[str, object]:
    return {
        "status": "ok",
        "checks": {
            "api": "ok",
            "database": "configured",
            "redis": "configured",
            "vault": "configured",
        },
    }

