"""Upgrade database to head using Alembic.
"""
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(__file__))
BACKEND = os.path.join(ROOT, "backend")
if BACKEND not in sys.path:
    sys.path.insert(0, BACKEND)

env = os.environ.copy()
# Let user override DATABASE_URL; otherwise read from backend config
DATABASE_URL = env.get('DATABASE_URL')
if DATABASE_URL is None:
    # try to import settings
    try:
        from app.core.config import settings

        DATABASE_URL = settings.DATABASE_URL
    except Exception:
        raise RuntimeError("DATABASE_URL not set in environment and settings import failed")

env['DATABASE_URL'] = DATABASE_URL

subprocess.check_call([sys.executable, '-m', 'alembic', 'upgrade', 'head'], env=env, cwd=ROOT)
