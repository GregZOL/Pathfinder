"""API de recommandation métiers (utilise solution.App)."""

from __future__ import annotations

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.security import get_current_user
from app.db.session import get_db
from app.services.catalog import search_occupations
from app.services.telemetry import log_event
from app.services.recommendation import suggest_with_catalog
from app.schemas.recommendation import SuggestIn, SuggestItem

router = APIRouter()


@router.post("/suggest", response_model=list[SuggestItem])
def suggest(demande: SuggestIn, db: Session = Depends(get_db), user=Depends(get_current_user)) -> list[SuggestItem]:
    """Calcule 3–5 suggestions de métiers à partir du catalogue."""
    occupations = search_occupations(db, search=None, industry=None, limit=1000)
    suggestions = suggest_with_catalog(
        mbti_code=demande.mbti_code,
        interests=demande.interests,
        strengths=demande.strengths,
        occupations=occupations,
        top=5,
    )
    log_event(db, event_type="recommendation_viewed", payload={"count": len(suggestions)}, user_id=user.id)
    return [SuggestItem(**item) for item in suggestions]
