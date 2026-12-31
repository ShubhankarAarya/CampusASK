from fastapi import APIRouter

from app.api.v1.health import router as health_router

api_router = APIRouter()
api_router.include_router(health_router)
from app.api.v1.database_health import router as database_health_router

api_router.include_router(database_health_router)
