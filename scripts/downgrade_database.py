"""Downgrade database by one revision using Alembic.
"""
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(__file__))
BACKEND = os.path.join(ROOT, "backend")
if BACKEND not in sys.path:
    sys.path.insert(0, BACKEND)

env = os.environ.copy()
if 'DATABASE_URL' not in env:
    try:
        from app.core.config import settings
        env['DATABASE_URL'] = settings.DATABASE_URL
    except Exception:
        pass

subprocess.check_call([sys.executable, '-m', 'alembic', 'downgrade', '-1'], env=env, cwd=ROOT)
