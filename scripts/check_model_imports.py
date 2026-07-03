from pathlib import Path
import sys
import importlib

ROOT = Path(__file__).resolve().parents[1]
BACKEND = ROOT / 'backend'
if str(BACKEND) not in sys.path:
    sys.path.insert(0, str(BACKEND))

models_dir = BACKEND / 'app' / 'models'
errors = []
for module_path in sorted(models_dir.glob('*.py')):
    if module_path.name == '__init__.py':
        continue
    module_name = f'app.models.{module_path.stem}'
    try:
        importlib.import_module(module_name)
        print('OK', module_name)
    except Exception as exc:
        errors.append((module_name, exc))
        print('ERR', module_name, type(exc).__name__, exc)
print('done', len(errors), 'errors')
