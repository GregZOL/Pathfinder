"""Schemas liés aux plans personnalisés."""

from __future__ import annotations

from pydantic import BaseModel, Field


class PlanRequest(BaseModel):
    """Demande d'aperçu/déverrouillage de plan."""

    occupation_id: int


class PlanPreviewOut(BaseModel):
    """Réponse pour l'aperçu de plan."""

    preview_text: str


class UnlockIn(BaseModel):
    """Payload pour déverrouiller un plan."""

    beta_code: str = Field(description="Code d'accès bêta pour débloquer le plan")
    occupation_id: int


class PlanOut(BaseModel):
    """Plan complet retourné au client."""

    id: int
    plan_text: str
    unlocked: bool

