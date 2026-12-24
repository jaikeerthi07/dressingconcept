import sys
from pathlib import Path

# Add backend root to sys.path so `app` and `config` can be imported on Vercel
BE_ROOT = Path(__file__).resolve().parents[1]
if str(BE_ROOT) not in sys.path:
    sys.path.insert(0, str(BE_ROOT))

from app import create_app, db
from app.models.login import login
from app.models.usertype import UserType

app = create_app()

with app.app_context():
    db.create_all()
    # Seed default Admin user type and login account for fresh SQLite DB on Vercel
    if not UserType.query.filter_by(name='Admin').first():
        db.session.add(UserType(name='Admin', permissions='{}'))
        db.session.commit()
    if not login.query.filter_by(email='admin@dressingconcept.com').first():
        db.session.add(login(
            email='admin@dressingconcept.com',
            username='Administrator',
            password='Admin@123'
        ))
        db.session.commit()
