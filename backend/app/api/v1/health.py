from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import APIRouter, Depends

from app.api.dependencies import get_db
from app.cache.redis_client import health_check
from app.schemas.health import HealthResponse

router = APIRouter()


@router.get("/health", response_model=HealthResponse, tags=["health"])
async def health(session: AsyncSession = Depends(get_db)) -> HealthResponse:
    await session.execute(select(1))
    cache_available = await health_check()
    return HealthResponse(status="ok", database=True, cache=cache_available)
