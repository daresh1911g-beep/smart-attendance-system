from pydantic import BaseModel


class HealthResponse(BaseModel):  # type: ignore[misc]
    model_config = {
        "from_attributes": True,
    }

    status: str
    database: bool
    cache: bool
