"""Run seed migrations (upgrade to the seed revision).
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

# Seed is part of migrations (0002_seed)
subprocess.check_call([sys.executable, '-m', 'alembic', 'upgrade', 'head'], env=env, cwd=ROOT)
