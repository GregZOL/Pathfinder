"""Recommandations métier (version simple et assumée).

A quoi ça sert:
- Donner 3–5 idées de métiers plausibles à partir du profil (MBTI,
  intérêts, forces) en croisant avec notre petit catalogue.

Comment ça marche:
- On compte les recouvrements entre ce que la personne donne et les
  champs du métier (skills, softskills, tags). On additionne des points
  avec des poids très simples.

Résultat attendu:
- Une liste courte de propositions triées avec un score lisible (0–100)
  et une justification en texte normal.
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
    mbti_code: str = Field(json_schema_extra={"example": "INTJ-A"})
    interests: list[str] = Field(default_factory=list, json_schema_extra={"example": ["data", "web"]})
    strengths: list[str] = Field(default_factory=list, json_schema_extra={"example": ["maths", "programmation", "anglais"]})


class SuggestItem(BaseModel):
    id: int
    title: str
    score: int
    justification: str


@router.post("/suggest", response_model=list[SuggestItem])
def suggest(demande: SuggestIn, db: Session = Depends(get_db), user=Depends(get_current_user)):
    """Calcule 3–5 suggestions de métiers, simplement.

    A quoi ça sert: renvoyer une petite shortlist avec un score.
    Comment ça marche: on compte des recouvrements (voir plus haut).
    Résultat attendu: liste triée avec 3–5 éléments max.
    """
    code_mbti_simple = demande.mbti_code.split("-")[0].upper()
    traits_mbti = MBTI_TRAITS_MAP.get(code_mbti_simple, [])
    metiers = search_occupations(db, search=None, industry=None, limit=1000)

    def recouvrement(liste_a: list[str], liste_b: list[str]) -> set[str]:
        """Petit utilitaire: éléments communs (en minuscule, trim)."""
        ensemble_a = {x.strip().lower() for x in liste_a}
        ensemble_b = {x.strip().lower() for x in liste_b}
        return ensemble_a & ensemble_b

    propositions: list[SuggestItem] = []
    for met in metiers:
        competences = met.get("skills", [])
        soft = met.get("softskills", [])
        etiquettes = met.get("tags", [])
        m1 = len(recouvrement(competences, demande.strengths))
        m2 = len(recouvrement(soft, traits_mbti))
        m3 = len(recouvrement(etiquettes, demande.interests))

        # Points bruts (on donne plus de poids aux compétences techniques)
        raw = 3 * m1 + 2 * m2 + 2 * m3
        denom = max(1, 3 * len(demande.strengths) + 2 * len(traits_mbti) + 2 * len(demande.interests))
        score = int(round(100 * raw / denom))

        raisons_brutes = []
        if m1:
            raisons_brutes.append("compétences alignées")
        if m2:
            raisons_brutes.append("softskills proches du profil")
        if m3:
            raisons_brutes.append("intérêts correspondants")
        explication = ", ".join(raisons_brutes) if raisons_brutes else "affinité générale"

        propositions.append(
            SuggestItem(id=met["id"], title=met["title"], score=score, justification=explication)
        )

    # Tri, on garde les 5 meilleurs
    propositions.sort(key=lambda x: x.score, reverse=True)
    out = propositions[:5]
    # Télémétrie (mini journalisation maison)
    log_event(db, event_type="recommendation_viewed", payload={"count": len(out)}, user_id=user.id)
    return out
