from fastapi import APIRouter, HTTPException
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError

from app.database.session import get_engine

router = APIRouter(tags=["Health"])


@router.get("/health/database", summary="Check PostgreSQL connectivity")
async def database_health() -> dict[str, str]:
    try:
        async with get_engine().connect() as connection:
            await connection.execute(text("SELECT 1"))
    except (RuntimeError, SQLAlchemyError) as exc:
        raise HTTPException(
            status_code=503,
            detail="Database is unavailable or not configured.",
        ) from exc
    return {"status": "ok", "database": "available"}
