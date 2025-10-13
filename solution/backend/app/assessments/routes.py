"""Évaluations (mini test de personnalité type MBTI).

A quoi ça sert:
- Donner une base simple pour discuter du profil (un code 4 lettres)
  et quelques dimensions.

Comment ça marche:
- On lit une liste de questions depuis un JSON local. Le client envoie
  des réponses, on applique un scoring transparent côté serveur.

Résultat attendu:
- Un code type "INTJ-A" et un dictionnaire de dimensions.
"""
from __future__ import annotations

import json
from pathlib import Path
from typing import Dict, List

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.db.models import AssessmentResult, UserProfile
from app.core.security import get_current_user
from app.assessments.scoring import score_mbti
from app.telemetry.events import log_event


router = APIRouter()


DATA_PATH = Path(__file__).resolve().parent / "data" / "mbti_v1.json"


class QuestionsOut(BaseModel):
    items: List[dict]


class ScoreIn(BaseModel):
    answers: Dict[str, float] = Field(description="Mapping question_id -> value in [-2..+2]")


class ScoreOut(BaseModel):
    code: str
    dims: dict


from functools import lru_cache


@lru_cache(maxsize=1)
def load_questions() -> list[dict]:
    """Load MBTI-like questions from bundled JSON."""
    with DATA_PATH.open("r", encoding="utf-8") as f:
        return json.load(f)


@router.get("/mbti", response_model=QuestionsOut)
def get_mbti_questions() -> QuestionsOut:
    """Retourne la liste de questions.

    A quoi ça sert: afficher un petit questionnaire côté front.
    Comment ça marche: on charge le JSON empaqueté.
    Résultat attendu: une liste d'items (id, texte, axe...)
    """
    return {"items": load_questions()}


@router.post("/mbti/score", response_model=ScoreOut)
def score(reponses: ScoreIn, db: Session = Depends(get_db), user=Depends(get_current_user)) -> ScoreOut:
    """Calcule le type à 4 lettres et enregistre.

    A quoi ça sert: produire un code synthétique pour la suite.
    Comment ça marche: on agrège les réponses et on calcule un code.
    Résultat attendu: `{code, dims}` + sauvegarde en base.
    """
    code, dims = score_mbti(reponses.answers)
    # Persist assessment
    res = AssessmentResult(
        user_id=user.id, type="mbti", scores_json=json.dumps(dims), result_code=code
    )
    db.add(res)
    # Update profile
    profile = db.get(UserProfile, user.id)
    if not profile:
        profile = UserProfile(user_id=user.id)
        db.add(profile)
    profile.last_mbti_code = code
    db.commit()
    # Telemetry
    log_event(db, event_type="assessment_completed", payload={"type": "mbti", "code": code}, user_id=user.id)
    return {"code": code, "dims": dims}
