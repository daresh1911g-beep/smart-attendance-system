from typing import Any, cast

from sqlalchemy.ext.asyncio import AsyncSession

from app.models.user import User
from app.repositories.base import BaseRepository


class UserRepository(BaseRepository):
    def __init__(self, session: AsyncSession) -> None:
        super().__init__(User, session)

    async def get(self, entity_id: Any) -> User | None:
        return cast(User | None, await super().get(entity_id))

    async def list(self, limit: int = 50, offset: int = 0) -> list[User]:
        return cast(list[User], await super().list(limit=limit, offset=offset))
