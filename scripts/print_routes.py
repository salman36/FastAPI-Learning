import sys
from pathlib import Path

# ensure project root is on sys.path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from main import app

for r in app.routes:
    methods = list(getattr(r, 'methods', []))
    endpoint = getattr(r, 'endpoint', None)
    endpoint_name = endpoint.__name__ if endpoint is not None else None
    print(r.path, methods, endpoint_name)
