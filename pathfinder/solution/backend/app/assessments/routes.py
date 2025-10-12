"""Assessment endpoints for MBTI-like test.

Provides endpoints to fetch questions and score submissions.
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


def load_questions() -> list[dict]:
    """Load MBTI-like questions from bundled JSON."""
    with DATA_PATH.open("r", encoding="utf-8") as f:
        return json.load(f)


@router.get("/mbti", response_model=QuestionsOut)
def get_mbti_questions() -> QuestionsOut:
    """Return the list of MBTI-like questions (client may paginate)."""
    return {"items": load_questions()}


@router.post("/mbti/score", response_model=ScoreOut)
def score(payload: ScoreIn, db: Session = Depends(get_db), user=Depends(get_current_user)) -> ScoreOut:
    """Score MBTI-like answers and persist the assessment result.

    Also updates the user's profile with the last MBTI code and logs an audit event.
    """
    code, dims = score_mbti(payload.answers)
    # Persist assessment
    res = AssessmentResult(
        user_id=user.id, type="mbti", scores_json=json.dumps(dims), result_code=code
    )
    db.add(res)
    # Update profile
    profile = db.query(UserProfile).get(user.id)
    if not profile:
        profile = UserProfile(user_id=user.id)
        db.add(profile)
    profile.last_mbti_code = code
    db.commit()
    # Telemetry
    log_event(db, event_type="assessment_completed", payload={"type": "mbti", "code": code}, user_id=user.id)
    return {"code": code, "dims": dims}

