"""Recommendation endpoint using a transparent heuristic.

The heuristic blends overlaps between user inputs (MBTI traits, interests,
and strong subjects) and occupation metadata (skills, softskills, tags).
"""
from __future__ import annotations

from typing import Any
from fastapi import APIRouter, Depends
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session

from app.core.security import get_current_user
from app.db.session import get_db
from app.catalog.service import search_occupations
from app.telemetry.events import log_event


router = APIRouter()


MBTI_TRAITS_MAP: dict[str, list[str]] = {
    # Very lightweight mapping for illustration
    "INTJ": ["logique", "autonomie", "abstraction"],
    "INTP": ["analyse", "abstraction", "curiosité"],
    "ENTJ": ["leadership", "organisation", "logique"],
    "ENTP": ["créativité", "débat", "curiosité"],
    "INFJ": ["empathie", "vision", "conseil"],
    "INFP": ["valeurs", "créativité", "empathie"],
    "ENFJ": ["communication", "leadership", "empathie"],
    "ENFP": ["créativité", "énergie", "communication"],
    "ISTJ": ["rigueur", "fiabilité", "organisation"],
    "ISFJ": ["soin", "fiabilité", "empathie"],
    "ESTJ": ["organisation", "pragmatisme", "leadership"],
    "ESFJ": ["soutien", "relationnel", "organisation"],
    "ISTP": ["pratique", "logique", "dépannage"],
    "ISFP": ["pratique", "créativité", "calme"],
    "ESTP": ["action", "réactivité", "pratique"],
    "ESFP": ["énergie", "sociabilité", "créativité"],
}


class SuggestIn(BaseModel):
    mbti_code: str = Field(example="INTJ-A")
    interests: list[str] = Field(default_factory=list, example=["data", "web"])
    strengths: list[str] = Field(default_factory=list, example=["maths", "programmation", "anglais"])


class SuggestItem(BaseModel):
    id: int
    title: str
    score: int
    justification: str


@router.post("/suggest", response_model=list[SuggestItem])
def suggest(payload: SuggestIn, db: Session = Depends(get_db), user=Depends(get_current_user)):
    """Return top 3–5 occupation suggestions with a transparent score.

    The score normalizes the weighted overlap into a 0–100 range.
    """
    base_code = payload.mbti_code.split("-")[0].upper()
    traits = MBTI_TRAITS_MAP.get(base_code, [])
    occs = search_occupations(db, search=None, industry=None, limit=1000)

    def overlap(a: list[str], b: list[str]) -> set[str]:
        la = {x.strip().lower() for x in a}
        lb = {x.strip().lower() for x in b}
        return la & lb

    suggestions: list[SuggestItem] = []
    for o in occs:
        skills = o.get("skills", [])
        softskills = o.get("softskills", [])
        tags = o.get("tags", [])
        m1 = len(overlap(skills, payload.strengths))
        m2 = len(overlap(softskills, traits))
        m3 = len(overlap(tags, payload.interests))

        # Weighted raw points
        raw = 3 * m1 + 2 * m2 + 2 * m3
        denom = max(1, 3 * len(payload.strengths) + 2 * len(traits) + 2 * len(payload.interests))
        score = int(round(100 * raw / denom))

        just_parts = []
        if m1:
            just_parts.append("compétences alignées")
        if m2:
            just_parts.append("softskills proches du profil")
        if m3:
            just_parts.append("intérêts correspondants")
        justification = ", ".join(just_parts) if just_parts else "affinité générale"

        suggestions.append(SuggestItem(id=o["id"], title=o["title"], score=score, justification=justification))

    # Sort and keep top 3–5
    suggestions.sort(key=lambda x: x.score, reverse=True)
    out = suggestions[:5]
    # Telemetry
    log_event(db, event_type="recommendation_viewed", payload={"count": len(out)}, user_id=user.id)
    return out

