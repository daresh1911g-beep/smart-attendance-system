from typing import Any

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.identity import Identity
from app.repositories.base import BaseRepository


class IdentityRepository(BaseRepository):
    def __init__(self, session: AsyncSession) -> None:
        super().__init__(Identity, session)

    async def get_by_provider(self, provider: str, provider_id: str) -> Identity | None:
        statement = select(Identity).where(
            Identity.provider == provider,
            Identity.provider_id == provider_id,
        )
        result = await self.session.execute(statement)
        return result.scalars().first()

    async def list_by_user(self, user_id: Any) -> list[Identity]:
        statement = select(Identity).where(Identity.user_id == user_id)
        result = await self.session.execute(statement)
        return list(result.scalars().all())
