from typing import Any, Iterable, List, Optional, Type

from sqlalchemy import desc, select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import InstrumentedAttribute


class BaseRepository:
    def __init__(self, model: Type[Any], session: AsyncSession) -> None:
        self.model = model
        self.session = session

    async def create(self, **data: Any) -> Any:
        instance = self.model(**data)
        self.session.add(instance)
        await self.session.flush()
        return instance

    async def get(self, entity_id: Any) -> Any | None:
        statement = select(self.model).where(self.model.id == entity_id)
        result = await self.session.execute(statement)
        return result.scalars().first()

    async def list(self, limit: int = 50, offset: int = 0) -> List[Any]:
        statement = select(self.model).offset(offset).limit(limit)
        result = await self.session.execute(statement)
        return list(result.scalars().all())

    async def filter(self, **conditions: Any) -> List[Any]:
        statement = select(self.model).filter_by(**conditions)
        result = await self.session.execute(statement)
        return list(result.scalars().all())

    async def paginate(
        self,
        limit: int = 50,
        offset: int = 0,
        order_by: Optional[InstrumentedAttribute] = None,
        descending: bool = False,
        **filters: Any,
    ) -> List[Any]:
        statement = select(self.model).filter_by(**filters)
        if order_by is not None:
            statement = statement.order_by(desc(order_by) if descending else order_by)
        statement = statement.offset(offset).limit(limit)
        result = await self.session.execute(statement)
        return list(result.scalars().all())

    async def update(self, instance: Any, **data: Any) -> Any:
        for field, value in data.items():
            setattr(instance, field, value)
        instance.version = getattr(instance, "version", 0) + 1
        self.session.add(instance)
        await self.session.flush()
        return instance

    async def soft_delete(self, instance: Any) -> Any:
        instance.deleted_at = instance.deleted_at or instance.created_at
        instance.is_active = False
        self.session.add(instance)
        await self.session.flush()
        return instance

    async def restore(self, instance: Any) -> Any:
        instance.deleted_at = None
        instance.is_active = True
        self.session.add(instance)
        await self.session.flush()
        return instance

    async def bulk_create(self, rows: Iterable[dict[str, Any]]) -> List[Any]:
        instances = [self.model(**row) for row in rows]
        self.session.add_all(instances)
        await self.session.flush()
        return instances
