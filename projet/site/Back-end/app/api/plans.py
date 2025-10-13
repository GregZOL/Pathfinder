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

from typing import Any
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.config import settings
from app.core.security import get_current_user
from app.db.session import get_db
from app.db.models import PersonalizedPlan, UserProfile
from app.services.catalog import get_occupation, load_resources
from app.services.plans import generate_plan
from app.services.telemetry import log_event
from app.utils.error_handling import err
from app.services.analysis import build_plan_insights
from app.utils.error_codes import ErrorCode as EC
from app.schemas.plans import PlanRequest, PlanPreviewOut, UnlockIn, PlanOut


router = APIRouter()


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
        raise HTTPException(status_code=404, detail=err(EC.PLAN_404, "Occupation inconnue", hint="Vérifiez l'identifiant"))
    # Sélection rapide: on filtre par tags si possible
    ressources = pick_resources_for_occupation(metier)
    profile = build_profile_dict(db, user.id)
    insights = {}
    mbti_code = profile.get("last_mbti_code") or "INTJ-A"
    raw_interests = profile.get("interests", [])
    strengths = list(set(raw_interests or []) or (metier.get("skills", []) if isinstance(metier, dict) else []))
    try:
        insights = build_plan_insights(mbti_code=mbti_code, interests=raw_interests, strengths=strengths)
    except HTTPException as exc:
        if exc.status_code >= 500:
            log_event(db, event_type="analysis_failed", payload={"plan_preview": True, "detail": str(exc.detail)})
        else:
            raise exc
    texte_plan = generate_plan(
        user={"id": user.id, "email": user.email},
        occupation=metier,
        mbti_code=mbti_code,
        resources=ressources,
        profile=profile,
        insights=insights,
    )
    # On renvoie juste ~30 lignes pour l'aperçu
    apercu = "\n".join(texte_plan.splitlines()[:30])
    log_event(db, event_type="plan_previewed", payload={"occupation_id": demande.occupation_id}, user_id=user.id)
    return {"preview_text": apercu}


@router.post("/unlock", response_model=PlanOut)
def unlock(demande: UnlockIn, db: Session = Depends(get_db), user=Depends(get_current_user)):
    """Déverrouille et persiste le plan complet si le code est bon."""
    if demande.beta_code != settings.beta_code:
        raise HTTPException(status_code=403, detail=err(EC.PLAN_403, "Code bêta invalide", hint="Vérifiez BETA_CODE côté serveur"))
    metier = get_occupation(db, demande.occupation_id)
    if not metier:
        raise HTTPException(status_code=404, detail=err(EC.PLAN_404, "Occupation inconnue", hint="Vérifiez l'identifiant"))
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
    insights = {}
    mbti_code = profile.get("last_mbti_code") or "INTJ-A"
    raw_interests = profile.get("interests", [])
    strengths = list(set(raw_interests or []) or (metier.get("skills", []) if isinstance(metier, dict) else []))
    try:
        insights = build_plan_insights(mbti_code=mbti_code, interests=raw_interests, strengths=strengths)
    except HTTPException as exc:
        if exc.status_code >= 500:
            log_event(db, event_type="analysis_failed", payload={"plan_unlock": True, "detail": str(exc.detail)})
        else:
            raise exc
    texte_plan = generate_plan(
        user={"id": user.id, "email": user.email},
        occupation=metier,
        mbti_code=mbti_code,
        resources=ressources,
        profile=profile,
        insights=insights,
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
        raise HTTPException(status_code=404, detail=err(EC.PLAN_404, "Plan introuvable", hint="Vérifiez l'identifiant"))
    if not plan.unlocked:
        raise HTTPException(status_code=402, detail=err(EC.PLAN_LOCKED, "Plan verrouillé"))
    return {"id": plan.id, "plan_text": plan.plan_text, "unlocked": True}
