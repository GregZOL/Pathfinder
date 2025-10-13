"""Point d'entrée FastAPI (version simple et assumée)."""

from __future__ import annotations

import sys
from pathlib import Path
from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session
from starlette.exceptions import HTTPException as StarletteHTTPException

ROOT_DIR = Path(__file__).resolve().parents[3]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from app.core.config import settings
from app.db.session import Base, engine, get_db, SessionLocal
from app.services.catalog import ensure_seed_data
from app.utils.error_handling import err
from app.utils.error_codes import ErrorCode as EC
from app.api import (
    users as users_api,
    assessments as assessments_api,
    catalog as catalog_api,
    recommendation as recommendation_api,
    plans as plans_api,
    admin as admin_api,
    payments as payments_api,
    analysis as analysis_api,
)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Initialise la base et le catalogue au démarrage FastAPI."""
    Base.metadata.create_all(bind=engine)
    with SessionLocal() as db:
        ensure_seed_data(db)
    yield


app = FastAPI(title="PathFinder MVP", lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:8080",
        "http://localhost:8080",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(users_api.router, prefix="/auth", tags=["auth"])
app.include_router(assessments_api.router, prefix="/assessments", tags=["assessments"])
app.include_router(catalog_api.router, prefix="/catalog", tags=["catalog"])
app.include_router(recommendation_api.router, prefix="/recommendation", tags=["recommendation"])
app.include_router(plans_api.router, prefix="/plans", tags=["plans"])
app.include_router(admin_api.router, prefix="/admin", tags=["admin"])
app.include_router(payments_api.router, prefix="/payments", tags=["payments"])
app.include_router(analysis_api.router, prefix="/analysis", tags=["analysis"])


def _bootstrap_now() -> None:
    """Assure la disponibilité de la base lors d'import direct (pytest)."""
    Base.metadata.create_all(bind=engine)
    with SessionLocal() as db:
        ensure_seed_data(db)


_bootstrap_now()


@app.get("/health")
def health() -> dict:
    return {"ok": True, "env": settings.env_name}


@app.get("/health/details")
def health_details() -> dict:
    with SessionLocal() as db:
        from app.db.models import Occupation

        try:
            count = db.query(Occupation).count()
        except Exception as exc:  # pylint: disable=broad-except
            return {"ok": False, "error": str(exc), "env": settings.env_name}
    return {"ok": True, "env": settings.env_name, "catalog_occupations": count}


@app.exception_handler(StarletteHTTPException)
async def http_exception_handler(request: Request, exc: StarletteHTTPException):
    detail = exc.detail
    if isinstance(detail, dict) and "code" in detail and "message" in detail:
        return JSONResponse(status_code=exc.status_code, content=detail)
    return JSONResponse(
        status_code=exc.status_code,
        content=err(code=f"HTTP-{exc.status_code}", message=str(detail or "Erreur"), hint="Voir les logs serveur"),
    )


@app.exception_handler(Exception)
async def unhandled_exception_handler(request: Request, exc: Exception):  # pylint: disable=broad-except
    return JSONResponse(
        status_code=500,
        content=err(code=EC.SRV_500, message="Erreur serveur inattendue", hint=str(exc.__class__.__name__)),
    )
