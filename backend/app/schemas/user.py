from pydantic import BaseModel
from uuid import UUID


class UserRead(BaseModel):  # type: ignore[misc]
    model_config = {
        "from_attributes": True,
    }

    id: UUID
    email: str
    full_name: str | None
    is_active: bool
