from typing import Any

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.permission import Permission
from app.models.role import Role
from app.repositories.base import BaseRepository


class PermissionRepository(BaseRepository):
    def __init__(self, session: AsyncSession) -> None:
        super().__init__(Permission, session)

    async def get_by_name(self, name: str) -> Permission | None:
        statement = select(Permission).where(Permission.name == name)
        result = await self.session.execute(statement)
        return result.scalars().first()

    async def list_for_role(self, role_id: Any) -> list[Permission]:
        statement = select(Permission).join(Permission.roles).where(Role.id == role_id)
        result = await self.session.execute(statement)
        return list(result.scalars().all())
