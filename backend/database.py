"""
SAFE-SHIELD AI X — Database Configuration
SQLAlchemy setup with SQLite (migration-ready for PostgreSQL)
"""

import os
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# Database URL — swap to PostgreSQL by changing this single line
# PostgreSQL: "postgresql://user:password@localhost/safeshield"
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./safeshield.db")

# SQLite-specific: check_same_thread=False needed for FastAPI async
connect_args = {"check_same_thread": False} if "sqlite" in DATABASE_URL else {}

engine = create_engine(
    DATABASE_URL,
    connect_args=connect_args,
    echo=False,
    pool_pre_ping=True,
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()


def get_db():
    """Dependency injection for database sessions."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def init_db():
    """Create all tables. Called on application startup."""
    Base.metadata.create_all(bind=engine)
