import asyncio
import os

import pytest
from sqlalchemy.ext.asyncio import create_async_engine


@pytest.mark.asyncio
async def test_can_connect_db():
    url = os.getenv('DATABASE_URL', 'postgresql+asyncpg://postgres:postgres@localhost:5432/attendance')
    engine = create_async_engine(url)
    async with engine.begin() as conn:
        # simple noop to validate connection / dialect
        await conn.run_sync(lambda session: None)
