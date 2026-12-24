import sys
from pathlib import Path

# Add backend root to sys.path so `app` and `config` can be imported on Vercel
BE_ROOT = Path(__file__).resolve().parents[1]
if str(BE_ROOT) not in sys.path:
    sys.path.insert(0, str(BE_ROOT))

from app import create_app, db

app = create_app()

with app.app_context():
    db.create_all()
