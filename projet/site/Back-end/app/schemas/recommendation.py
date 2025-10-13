"""Schemas pour les recommandations métiers."""

from __future__ import annotations

from pydantic import BaseModel, Field


class SuggestIn(BaseModel):
    mbti_code: str = Field(json_schema_extra={"example": "INTJ-A"})
    interests: list[str] = Field(default_factory=list, json_schema_extra={"example": ["data", "web"]})
    strengths: list[str] = Field(default_factory=list, json_schema_extra={"example": ["maths", "programmation", "anglais"]})


class SuggestItem(BaseModel):
    id: int
    title: str
    score: int
    justification: str

