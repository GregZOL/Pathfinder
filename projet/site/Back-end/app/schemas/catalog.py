"""Schemas pour les métiers du catalogue."""

from __future__ import annotations

from pydantic import BaseModel


class OccupationOut(BaseModel):
    id: int
    title: str
    industry: str | None = None
    skills: list[str]
    softskills: list[str]
    tags: list[str]

