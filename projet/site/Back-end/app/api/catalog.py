"""Catalog endpoints for occupations."""
from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.services.catalog import search_occupations, get_occupation
from app.utils.error_handling import err
from app.utils.error_codes import ErrorCode as EC
from app.schemas.catalog import OccupationOut


router = APIRouter()


@router.get("/occupations", response_model=list[OccupationOut])
def list_occupations(
    search: str | None = Query(None),
    industry: str | None = Query(None),
    db: Session = Depends(get_db),
):
    """List occupations with optional filters.

    En cas d'erreur DB, on renvoie un message normalisé.
    """
    try:
        return search_occupations(db, search=search, industry=industry)
    except Exception as e:
        raise HTTPException(status_code=500, detail=err(EC.CAT_LIST, "Erreur en listant les métiers", hint=str(e.__class__.__name__)))


@router.get("/occupations/{occ_id}", response_model=OccupationOut)
def get_occupation_by_id(occ_id: int, db: Session = Depends(get_db)):
    """Get one occupation by id."""
    item = get_occupation(db, occ_id)
    if not item:
        raise HTTPException(status_code=404, detail=err(EC.CAT_404, "Occupation introuvable", hint="Vérifiez l'identifiant"))
    return item
