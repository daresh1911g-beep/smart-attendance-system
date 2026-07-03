"""Reset database: downgrade to base, drop all, upgrade head, and seed.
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

# Downgrade all
subprocess.check_call([sys.executable, '-m', 'alembic', 'downgrade', 'base'], env=env, cwd=ROOT)
# Upgrade
subprocess.check_call([sys.executable, '-m', 'alembic', 'upgrade', 'head'], env=env, cwd=ROOT)
# Seed (run seed migration)
subprocess.check_call([sys.executable, '-m', 'alembic', 'upgrade', 'head'], env=env, cwd=ROOT)
