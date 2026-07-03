from fastapi import APIRouter

from app.api.v1 import health, users, version

api_router = APIRouter()
api_router.include_router(health.router, prefix="/v1", tags=["health"])
api_router.include_router(version.router, prefix="/v1", tags=["version"])
api_router.include_router(users.router, prefix="/v1/users", tags=["users"])
