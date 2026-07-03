from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.department import Department
from app.repositories.base import BaseRepository


class DepartmentRepository(BaseRepository):
    def __init__(self, session: AsyncSession) -> None:
        super().__init__(Department, session)

    async def get_by_code(self, code: str) -> Department | None:
        statement = select(Department).where(Department.code == code)
        result = await self.session.execute(statement)
        return result.scalars().first()

    async def list_active(self, limit: int = 50, offset: int = 0) -> list[Department]:
        statement = select(Department).where(Department.is_active.is_(True)).offset(offset).limit(limit)
        result = await self.session.execute(statement)
        return list(result.scalars().all())
