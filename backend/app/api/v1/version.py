from fastapi import APIRouter

from app.core.config import settings

router = APIRouter()


@router.get("/version", tags=["version"])
async def version() -> dict[str, str]:
    return {
        "name": settings.PROJECT_NAME,
        "version": settings.PROJECT_VERSION,
    }
