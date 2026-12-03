"""
Seed database with sample complaints.
Run: python seed.py
Use --reset to delete existing data and re-seed (stop the server first).
"""

import argparse
import os
from pathlib import Path

from backend.config import DATABASE_DIR, DATABASE_URL
from backend.database.connection import Base, SessionLocal, engine, seed_data


def reset_database():
    """Delete database file and recreate tables."""
    db_path = DATABASE_DIR / "complaints.db"
    if db_path.exists():
        os.remove(db_path)
        print("[DB] Deleted existing database.")

    from backend.database import models  # noqa: F401

    Base.metadata.create_all(bind=engine)
    print("[DB] Created fresh tables.")


def main():
    parser = argparse.ArgumentParser(description="Seed the JanSetu complaints database")
    parser.add_argument(
        "--reset",
        action="store_true",
        help="Delete existing database and re-seed from scratch",
    )
    args = parser.parse_args()

    print("=" * 50)
    print("  Database Seeder")
    print("=" * 50)

    if args.reset:
        reset_database()

    db = SessionLocal()
    try:
        seed_data(db)
    finally:
        db.close()

    print("=" * 50)
    print("  Seeding complete!")
    print(f"  Database: {DATABASE_URL}")
    print("=" * 50)


if __name__ == "__main__":
    main()
