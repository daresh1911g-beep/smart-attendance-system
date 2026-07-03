from typing import Any

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.role import Role
from app.repositories.base import BaseRepository


class RoleRepository(BaseRepository):
    def __init__(self, session: AsyncSession) -> None:
        super().__init__(Role, session)

    async def get_by_name(self, name: str) -> Role | None:
        statement = select(Role).where(Role.name == name)
        result = await self.session.execute(statement)
        return result.scalars().first()

    async def list_with_permissions(self, limit: int = 50, offset: int = 0) -> list[Role]:
        statement = select(Role).offset(offset).limit(limit)
        result = await self.session.execute(statement)
        return list(result.scalars().all())
