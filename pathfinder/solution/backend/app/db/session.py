"""Database session and base configuration.

Defaults to SQLite for fast local dev, but supports MySQL via DSN.
"""
from __future__ import annotations

import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

from app.core.config import settings


# Default SQLite DB is placed under solution backend directory for isolation.
SQLITE_DSN = "sqlite:///./pathfinder.db"

DB_DSN = settings.mysql_dsn or SQLITE_DSN

# SQLite requires check_same_thread=False when used with FastAPI default threading model.
engine = create_engine(
    DB_DSN,
    connect_args=({} if settings.mysql_dsn else {"check_same_thread": False}),
)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


def get_db():
    """FastAPI dependency that yields a database session."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

