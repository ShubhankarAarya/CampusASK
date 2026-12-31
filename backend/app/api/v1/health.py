from fastapi import APIRouter

from app.core.config import get_settings

router = APIRouter(tags=["Health"])


@router.get("/health", summary="Check API health")
async def health_check() -> dict[str, str]:
    """Return a lightweight health status without checking external services."""
    settings = get_settings()
    return {"status": "ok", "service": settings.app_name}
