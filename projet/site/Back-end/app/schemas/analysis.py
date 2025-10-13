"""Schemas Pydantic pour les endpoints d'analyse."""

from __future__ import annotations

from pydantic import BaseModel, Field


class CompareIn(BaseModel):
    mbti_code: str = Field(..., description="Code MBTI (ex: INTJ-A)")
    interests: list[str] = Field(default_factory=list)
    strengths: list[str] = Field(default_factory=list)


class MatchOut(BaseModel):
    profile_id: str | None
    headline: str | None
    score: float
    matching_keywords: list[str]
    education: list[dict] | None = None
    experiences: list[dict] | None = None


class CompareOut(BaseModel):
    matches: list[MatchOut]
    recommended_studies: list[str]
    recommended_companies: list[str]
    estimated_cost: float

