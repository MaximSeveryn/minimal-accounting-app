"""
Database connection and initialization for SQLite via SQLAlchemy.
Creates tables and seeds test data on first run.
"""

import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# ─── Database path setup ──────────────────────────────────────────────
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")
os.makedirs(DATA_DIR, exist_ok=True)

DATABASE_URL = f"sqlite:///{os.path.join(DATA_DIR, 'accounting.db')}"

# ─── Engine and session ───────────────────────────────────────────────
engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False},
    echo=False,
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()


# ─── Database helpers ─────────────────────────────────────────────────

def get_db():
    """
    Session generator.
    Usage:
        db = next(get_db())
        ...
        db.close()
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def init_db():
    """
    Creates all tables and seeds test partners if the table is empty.
    Called once at application startup.
    """
    from database.models import Partner, JournalEntry  # noqa: F401

    Base.metadata.create_all(bind=engine)

    from utils.constants import SEED_PARTNERS

    db = SessionLocal()
    try:
        from database.models import Partner
        existing = db.query(Partner).count()
        if existing == 0:
            for p in SEED_PARTNERS:
                partner = Partner(name=p["name"], type=p["type"])
                db.add(partner)
            db.commit()
            print(f"✅ Seeded {len(SEED_PARTNERS)} test partners")
    finally:
        db.close()