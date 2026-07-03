from __future__ import annotations

from logging.config import fileConfig
import os
import sys
from pathlib import Path

from sqlalchemy import create_engine
from alembic import context

# ensure backend package is importable
ROOT = Path(__file__).resolve().parents[1]
BACKEND = ROOT / "backend"
if str(BACKEND) not in sys.path:
    sys.path.insert(0, str(BACKEND))

from app.db.base import Base

# this is the Alembic Config object, which provides
# access to the values within the .ini file in use.
config = context.config

# Interpret the config file for Python logging.
if config.config_file_name is not None:
    fileConfig(config.config_file_name)

# add your model's MetaData object here
target_metadata = Base.metadata


def run_migrations_online() -> None:
    database_url = os.getenv(
        "DATABASE_URL",
        config.get_main_option("sqlalchemy.url"),
    )
    if database_url is None:
        raise RuntimeError("DATABASE_URL is required to run migrations")

    # Alembic can't run against asyncpg directly; use a sync driver for DDL
    migration_url = database_url.replace("+asyncpg", "")
    connectable = create_engine(migration_url, future=True)

    with connectable.connect() as connection:
        context.configure(
            connection=connection,
            target_metadata=target_metadata,
            compare_type=True,
            render_as_batch=False,
            include_schemas=False,
        )

        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    raise RuntimeError("alembic offline mode not supported in this scaffold")
else:
    run_migrations_online()
