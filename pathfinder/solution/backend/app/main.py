"""FastAPI application entrypoint for Pathfinder MVP.

This module wires routers, initializes the database, and sets up
basic startup hooks like auto-seeding the catalog if empty.
"""
from fastapi import FastAPI
from sqlalchemy.orm import Session

from app.core.config import settings
from app.db.session import Base, engine, get_db
from app.catalog.service import ensure_seed_data

from app.users.routes import router as users
from app.assessments.routes import router as assessments
from app.catalog.routes import router as catalog
from app.recommendation.routes import router as recommendation
from app.plans.routes import router as plans
from app.admin.routes import router as admin
from app.bridge.analysis import mount_analysis_subapp


app = FastAPI(title="PathFinder MVP")

# Routers
app.include_router(users, prefix="/auth", tags=["auth"])
app.include_router(assessments, prefix="/assessments", tags=["assessments"])
app.include_router(catalog, prefix="/catalog", tags=["catalog"])
app.include_router(recommendation, prefix="/recommendation", tags=["recommendation"])
app.include_router(plans, prefix="/plans", tags=["plans"])
app.include_router(admin, prefix="/admin", tags=["admin"])


@app.on_event("startup")
def on_startup() -> None:
    """Create tables and seed catalog if required.

    Using SQLite by default; will use MySQL if `MYSQL_DSN` is provided.
    """
    Base.metadata.create_all(bind=engine)
    # Seed catalog if empty
    with next(get_db()) as db:  # type: ignore[call-arg]
        ensure_seed_data(db)
    # Bridge: mount existing AI analysis app if available
    mounted = mount_analysis_subapp(app)
    if mounted:
        # Optionally: we could log or print; kept silent to avoid noise
        pass


@app.get("/health")
def health() -> dict:
    """Simple health check endpoint."""
    return {"ok": True, "env": settings.env_name}
