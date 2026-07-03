import logging
from typing import Any, cast

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.v1.router import api_router
from app.core.config import settings
from app.core.exceptions import register_exception_handlers
from app.core.logger import configure_logging


def create_app() -> FastAPI:
    configure_logging()
    app = FastAPI(
        title=settings.PROJECT_NAME,
        version=settings.PROJECT_VERSION,
        docs_url="/api/docs",
        redoc_url="/api/redoc",
        openapi_url="/api/openapi.json",
        description="Smart Attendance backend API.",
    )

    app.add_middleware(
        cast(Any, CORSMiddleware),
        allow_origins=settings.CORS_ORIGINS,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    register_exception_handlers(app)

    @app.on_event("startup")
    async def startup_event() -> None:
        logging.getLogger("app").info("Starting Smart Attendance backend")

    @app.on_event("shutdown")
    async def shutdown_event() -> None:
        logging.getLogger("app").info("Shutting down Smart Attendance backend")

    app.include_router(api_router, prefix="/api")
    return app


app = create_app()
