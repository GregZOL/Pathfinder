"""Plan endpoints implementing preview and unlock (fake paywall)."""
from __future__ import annotations

import json
from typing import Any
from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session

from app.core.config import settings
from app.core.security import get_current_user
from app.db.session import get_db
from app.db.models import PersonalizedPlan, UserProfile
from app.catalog.service import get_occupation, load_resources
from app.plans.generator import generate_plan
from app.telemetry.events import log_event


router = APIRouter()


class PlanRequest(BaseModel):
    occupation_id: int


class PlanPreviewOut(BaseModel):
    preview_text: str


class UnlockIn(BaseModel):
    beta_code: str = Field(description="Beta access code to unlock plan")
    occupation_id: int


class PlanOut(BaseModel):
    id: int
    plan_text: str
    unlocked: bool


def build_profile_dict(db: Session, user_id: int) -> dict[str, Any]:
    prof = db.query(UserProfile).get(user_id)
    if not prof:
        return {}
    return {
        "birth_year": prof.birth_year,
        "education_level": prof.education_level,
        "region": prof.region,
        "interests": prof.interests,
        "last_mbti_code": prof.last_mbti_code,
    }


@router.post("/preview", response_model=PlanPreviewOut)
def preview(payload: PlanRequest, db: Session = Depends(get_db), user=Depends(get_current_user)):
    """Return a short preview (first page) of a generated plan (not persisted)."""
    occ = get_occupation(db, payload.occupation_id)
    if not occ:
        raise HTTPException(status_code=404, detail="Occupation not found")
    res_catalog = load_resources()
    # Simple resource pick: filter by first tag match
    tags = occ.get("tags", [])
    filtered = [r for r in res_catalog if any(t in r.get("tags", []) for t in tags)] or res_catalog
    profile = build_profile_dict(db, user.id)
    plan_text = generate_plan(user={"id": user.id, "email": user.email}, occupation=occ, mbti_code=profile.get("last_mbti_code") or "INTJ-A", resources=filtered, profile=profile)
    # Return only the first ~30 lines as preview
    preview = "\n".join(plan_text.splitlines()[:30])
    log_event(db, event_type="plan_previewed", payload={"occupation_id": payload.occupation_id}, user_id=user.id)
    return {"preview_text": preview}


@router.post("/unlock", response_model=PlanOut)
def unlock(payload: UnlockIn, db: Session = Depends(get_db), user=Depends(get_current_user)):
    """Unlock the full personalized plan if `beta_code` matches the server's value."""
    if payload.beta_code != settings.beta_code:
        raise HTTPException(status_code=403, detail="Invalid beta code")
    occ = get_occupation(db, payload.occupation_id)
    if not occ:
        raise HTTPException(status_code=404, detail="Occupation not found")
    # Reuse if already unlocked
    existing = (
        db.query(PersonalizedPlan)
        .filter(PersonalizedPlan.user_id == user.id, PersonalizedPlan.occupation_id == payload.occupation_id, PersonalizedPlan.unlocked == True)
        .first()
    )
    if existing:
        return {"id": existing.id, "plan_text": existing.plan_text, "unlocked": True}

    res_catalog = load_resources()
    tags = occ.get("tags", [])
    filtered = [r for r in res_catalog if any(t in r.get("tags", []) for t in tags)] or res_catalog
    profile = build_profile_dict(db, user.id)
    plan_text = generate_plan(user={"id": user.id, "email": user.email}, occupation=occ, mbti_code=profile.get("last_mbti_code") or "INTJ-A", resources=filtered, profile=profile)

    plan = PersonalizedPlan(user_id=user.id, occupation_id=payload.occupation_id, plan_text=plan_text, unlocked=True)
    db.add(plan)
    db.commit()
    db.refresh(plan)
    log_event(db, event_type="plan_unlocked", payload={"occupation_id": payload.occupation_id}, user_id=user.id)
    return {"id": plan.id, "plan_text": plan.plan_text, "unlocked": True}


@router.get("/{plan_id}", response_model=PlanOut)
def get_plan(plan_id: int, db: Session = Depends(get_db), user=Depends(get_current_user)):
    """Return a personalized plan if it belongs to the user and is unlocked."""
    plan = db.query(PersonalizedPlan).get(plan_id)
    if not plan or plan.user_id != user.id:
        raise HTTPException(status_code=404, detail="Plan not found")
    if not plan.unlocked:
        raise HTTPException(status_code=402, detail="Plan locked")
    return {"id": plan.id, "plan_text": plan.plan_text, "unlocked": True}

