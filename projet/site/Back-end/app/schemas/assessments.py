"""Schemas Pydantic pour les endpoints d'évaluation MBTI."""

from __future__ import annotations

from typing import Dict, List

from pydantic import BaseModel, Field


class QuestionsOut(BaseModel):
    """Liste des questions MBTI."""

    items: List[dict]


class ScoreIn(BaseModel):
    """Réponses du questionnaire MBTI."""

    answers: Dict[str, float] = Field(description="Mapping question_id -> value in [-2..+2]")


class ScoreOut(BaseModel):
    """Résultat MBTI (code + dimensions)."""

    code: str
    dims: dict

