"""Plans personnalisés (aperçu + déverrouillage).

A quoi ça sert:
- Donner un aperçu rapide d'un plan personnalisé, puis permettre de
  débloquer le plan complet si l'utilisateur a le bon code.

Comment ça marche:
- On prend un métier cible, on pioche des ressources qui collent, puis
  on rend une template Markdown avec quelques règles simples.

Résultat attendu:
- Une chaîne Markdown. En aperçu on coupe à ~30 lignes, et en déverrouillé
  on stocke la version complète en base.
"""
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
    occupation_id: int  # id du métier cible


class PlanPreviewOut(BaseModel):
    preview_text: str


class UnlockIn(BaseModel):
    beta_code: str = Field(description="Code d'accès bêta pour débloquer le plan")
    occupation_id: int


class PlanOut(BaseModel):
    id: int
    plan_text: str
    unlocked: bool


def build_profile_dict(db: Session, user_id: int) -> dict[str, Any]:
    prof = db.get(UserProfile, user_id)
    if not prof:
        return {}
    return {
        "birth_year": prof.birth_year,
        "education_level": prof.education_level,
        "region": prof.region,
        "interests": prof.interests,
        "last_mbti_code": prof.last_mbti_code,
    }


def pick_resources_for_occupation(occupation: dict, max_items: int = 0) -> list[dict[str, Any]]:
    """Petit utilitaire pour filtrer des ressources qui collent à l'occupation.

    On privilégie un match sur les tags; si rien ne colle on renvoie tout
    le catalogue. Optionnellement on tronque la liste si `max_items` > 0.
    """
    res_catalog = load_resources()
    tags = occupation.get("tags", [])
    filtered = [r for r in res_catalog if any(t in r.get("tags", []) for t in tags)] or res_catalog
    return filtered[:max_items] if max_items else filtered


@router.post("/preview", response_model=PlanPreviewOut)
def preview(demande: PlanRequest, db: Session = Depends(get_db), user=Depends(get_current_user)):
    """Génère un aperçu rapide (non stocké)."""
    metier = get_occupation(db, demande.occupation_id)
    if not metier:
        raise HTTPException(status_code=404, detail="Occupation not found")
    # Sélection rapide: on filtre par tags si possible
    ressources = pick_resources_for_occupation(metier)
    profile = build_profile_dict(db, user.id)
    texte_plan = generate_plan(
        user={"id": user.id, "email": user.email},
        occupation=metier,
        mbti_code=profile.get("last_mbti_code") or "INTJ-A",
        resources=ressources,
        profile=profile,
    )
    # On renvoie juste ~30 lignes pour l'aperçu
    apercu = "\n".join(texte_plan.splitlines()[:30])
    log_event(db, event_type="plan_previewed", payload={"occupation_id": demande.occupation_id}, user_id=user.id)
    return {"preview_text": apercu}


@router.post("/unlock", response_model=PlanOut)
def unlock(demande: UnlockIn, db: Session = Depends(get_db), user=Depends(get_current_user)):
    """Déverrouille et persiste le plan complet si le code est bon."""
    if demande.beta_code != settings.beta_code:
        raise HTTPException(status_code=403, detail="Invalid beta code")
    metier = get_occupation(db, demande.occupation_id)
    if not metier:
        raise HTTPException(status_code=404, detail="Occupation not found")
    # Si déjà déverrouillé, on renvoie ce qui existe (pas de regénération)
    existing = (
        db.query(PersonalizedPlan)
        .filter(
            PersonalizedPlan.user_id == user.id,
            PersonalizedPlan.occupation_id == demande.occupation_id,
            PersonalizedPlan.unlocked == True,
        )
        .first()
    )
    if existing:
        return {"id": existing.id, "plan_text": existing.plan_text, "unlocked": True}

    ressources = pick_resources_for_occupation(metier)
    profile = build_profile_dict(db, user.id)
    texte_plan = generate_plan(
        user={"id": user.id, "email": user.email},
        occupation=metier,
        mbti_code=profile.get("last_mbti_code") or "INTJ-A",
        resources=ressources,
        profile=profile,
    )

    # Génération + sauvegarde si pas encore présent
    plan = PersonalizedPlan(
        user_id=user.id,
        occupation_id=demande.occupation_id,
        plan_text=texte_plan,
        unlocked=True,
    )
    db.add(plan)
    db.commit()
    db.refresh(plan)
    log_event(db, event_type="plan_unlocked", payload={"occupation_id": demande.occupation_id}, user_id=user.id)
    return {"id": plan.id, "plan_text": plan.plan_text, "unlocked": True}


@router.get("/{plan_id}", response_model=PlanOut)
def get_plan(plan_id: int, db: Session = Depends(get_db), user=Depends(get_current_user)):
    """Return a personalized plan if it belongs to the user and is unlocked."""
    plan = db.get(PersonalizedPlan, plan_id)
    if not plan or plan.user_id != user.id:
        raise HTTPException(status_code=404, detail="Plan not found")
    if not plan.unlocked:
        raise HTTPException(status_code=402, detail="Plan locked")
    return {"id": plan.id, "plan_text": plan.plan_text, "unlocked": True}
