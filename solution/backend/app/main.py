"""Point d'entrée FastAPI (version simple et assumée).

A quoi ça sert:
- Démarrer l'API, brancher les routes (auth, évaluation, catalogue,
  recommandations, plans) et mettre en place la base de données.

Comment ça marche:
- On construit l'app, on attache les routeurs, on crée les tables et on
  sème un catalogue si besoin. On fait un mini bootstrap immédiat pour
  que les tests puissent juste importer `app` sans se poser de questions.

Résultat attendu:
- Une API qui répond vite et simplement, idéale pour un MVP.
"""
from fastapi import FastAPI
from sqlalchemy.orm import Session

from app.core.config import settings
from app.db.session import Base, engine, get_db, SessionLocal
from app.catalog.service import ensure_seed_data

from app.users.routes import router as users
from app.assessments.routes import router as assessments
from app.catalog.routes import router as catalog
from app.recommendation.routes import router as recommendation
from app.plans.routes import router as plans
from app.admin.routes import router as admin


app = FastAPI(title="PathFinder MVP")  # on garde un nom simple et assumé

# Routers
app.include_router(users, prefix="/auth", tags=["auth"])
app.include_router(assessments, prefix="/assessments", tags=["assessments"])
app.include_router(catalog, prefix="/catalog", tags=["catalog"])
app.include_router(recommendation, prefix="/recommendation", tags=["recommendation"])
app.include_router(plans, prefix="/plans", tags=["plans"])
app.include_router(admin, prefix="/admin", tags=["admin"])


def _bootstrap_now() -> None:
    """Petit bootstrap immédiat pour les tests/imports.

    On crée les tables et on sème le catalogue tout de suite. Le même
    travail est refait au startup pour un usage serveur classique, mais
    l'appel ici garantit que les tests qui importent juste `app` sans
    contexte de lifespan ont une base prête.
    """
    try:
        Base.metadata.create_all(bind=engine)
        with SessionLocal() as db:
            ensure_seed_data(db)
    except Exception:
        # on évite de faire échouer l'import en cas de FS exotique
        pass


_bootstrap_now()


@app.on_event("startup")
def on_startup() -> None:
    """Au démarrage (serveur), on refait le bootstrap par sécurité.

    A quoi ça sert: éviter les surprises si on lance via uvicorn.
    Comment ça marche: même logique que _bootstrap_now.
    Résultat attendu: tables créées + catalogue prêt.
    """
    # 1) s'assurer que la base existe
    Base.metadata.create_all(bind=engine)
    # 2) semer les données du catalogue si besoin (occupations, etc.)
    with SessionLocal() as db:
        ensure_seed_data(db)


@app.get("/health")
def health() -> dict:
    """Petit endpoint santé (pratique pour un ping)."""
    return {"ok": True, "env": settings.env_name}
