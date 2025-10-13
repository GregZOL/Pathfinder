"""Connexion base de données (très pragmatique).

Par défaut on utilise SQLite (fichier local), c'est super pratique pour
tester. Si une variable `MYSQL_DSN` est fournie, on bascule sur MySQL.
Pas plus compliqué que ça.
"""
from __future__ import annotations

import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

from app.core.config import settings


# DSN SQLite par défaut (un petit fichier à côté de l'app)
SQLITE_DSN = "sqlite:///./pathfinder.db"

DB_DSN = settings.mysql_dsn or SQLITE_DSN

# Pour SQLite il faut ce flag avec FastAPI (threads)
engine = create_engine(
    DB_DSN,
    connect_args=({} if settings.mysql_dsn else {"check_same_thread": False}),
)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


def get_db():
    """Dépendance FastAPI: ouvre une session DB et la referme proprement."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
