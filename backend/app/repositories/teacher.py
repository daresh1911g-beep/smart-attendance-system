from typing import Any

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.teacher import Teacher
from app.repositories.base import BaseRepository


class TeacherRepository(BaseRepository):
    def __init__(self, session: AsyncSession) -> None:
        super().__init__(Teacher, session)

    async def get_by_employee_number(self, employee_number: str) -> Teacher | None:
        statement = select(Teacher).where(Teacher.employee_number == employee_number)
        result = await self.session.execute(statement)
        return result.scalars().first()

    async def list_by_department(self, department_id: Any, limit: int = 50, offset: int = 0) -> list[Teacher]:
        statement = select(Teacher).where(Teacher.department_id == department_id).offset(offset).limit(limit)
        result = await self.session.execute(statement)
        return list(result.scalars().all())
