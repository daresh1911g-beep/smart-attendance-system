from app.celery_app import celery_app


@celery_app.task(name="health.ping")  # type: ignore[misc]
def ping() -> dict[str, str]:
    return {"status": "ok"}
