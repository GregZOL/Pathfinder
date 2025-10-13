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

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from functools import lru_cache

from app.db.session import get_db
from app.db.models import AssessmentResult, UserProfile
from app.core.security import get_current_user
from app.services.assessments_scoring import score_mbti
from app.services.telemetry import log_event
from app.utils.paths import assessments_data_dir
from app.utils.error_handling import err
from app.utils.error_codes import ErrorCode as EC
from app.schemas.assessments import QuestionsOut, ScoreIn, ScoreOut


router = APIRouter()


DATA_PATH = assessments_data_dir() / "mbti_v1.json"



@lru_cache(maxsize=1)
def load_questions() -> list[dict]:
    """Load MBTI-like questions from bundled JSON.

    Normalise erreurs de lecture/JSON pour un retour propre.
    """
    try:
        with DATA_PATH.open("r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        raise HTTPException(status_code=500, detail=err(EC.ASMT_QUEST_IO, "Fichier de questions introuvable", hint=str(DATA_PATH)))
    except json.JSONDecodeError:
        raise HTTPException(status_code=500, detail=err(EC.ASMT_QUEST_FMT, "Questions mal formatées (JSON)", hint=str(DATA_PATH)))


@router.get("/mbti", response_model=QuestionsOut)
def get_mbti_questions() -> QuestionsOut:
    """Retourne la liste de questions.

    A quoi ça sert: afficher un petit questionnaire côté front.
    Comment ça marche: on charge le JSON empaqueté.
    Résultat attendu: une liste d'items (id, texte, axe...)
    """
    items = load_questions()
    if not items:
        raise HTTPException(status_code=500, detail=err(EC.ASMT_QUEST_EMPTY, "Aucune question disponible"))
    return {"items": items}


@router.post("/mbti/score", response_model=ScoreOut)
def score(reponses: ScoreIn, db: Session = Depends(get_db), user=Depends(get_current_user)) -> ScoreOut:
    """Calcule le type à 4 lettres et enregistre.

    A quoi ça sert: produire un code synthétique pour la suite.
    Comment ça marche: on agrège les réponses et on calcule un code.
    Résultat attendu: `{code, dims}` + sauvegarde en base.
    """
    if not reponses.answers:
        raise HTTPException(status_code=400, detail=err(EC.ASMT_EMPTY, "Aucune réponse fournie", hint="Remplir le questionnaire"))
    # Validation simple de l'intervalle attendu [-2..+2]
    bad = {k: v for k, v in reponses.answers.items() if not isinstance(v, (int, float)) or v < -2 or v > 2}
    if bad:
        raise HTTPException(status_code=400, detail=err(EC.ASMT_RANGE, "Valeurs hors plage [-2..+2]", invalid=bad))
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
