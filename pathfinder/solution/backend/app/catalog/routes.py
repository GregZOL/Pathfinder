"""Catalog endpoints for occupations."""
from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException, Query
from pydantic import BaseModel
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.catalog.service import search_occupations, get_occupation


router = APIRouter()


class OccupationOut(BaseModel):
    id: int
    title: str
    industry: str | None = None
    skills: list[str]
    softskills: list[str]
    tags: list[str]


@router.get("/occupations", response_model=list[OccupationOut])
def list_occupations(
    search: str | None = Query(None),
    industry: str | None = Query(None),
    db: Session = Depends(get_db),
):
    """List occupations with optional filters."""
    return search_occupations(db, search=search, industry=industry)


@router.get("/occupations/{occ_id}", response_model=OccupationOut)
def get_occupation_by_id(occ_id: int, db: Session = Depends(get_db)):
    """Get one occupation by id."""
    item = get_occupation(db, occ_id)
    if not item:
        raise HTTPException(status_code=404, detail="Occupation not found")
    return item

