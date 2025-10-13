"""Modèles ORM SQLAlchemy (tout-en-un, version simple).

On stocke certains champs "liste/dict" dans des colonnes TEXT en SQLite,
en sérialisant en JSON (rien d'exotique). Ça marche bien pour un MVP.
"""
from __future__ import annotations

from datetime import datetime, timezone
import json
from typing import Any, Optional

from sqlalchemy import (
    Column,
    Integer,
    String,
    DateTime,
    ForeignKey,
    Text,
    Boolean,
)
from sqlalchemy.orm import relationship

from app.db.session import Base


class JSONText:
    """Petit helper pour encoder/décoder du JSON dans des colonnes TEXT."""

    @staticmethod
    def dumps(value: Any) -> str:
        return json.dumps(value or {})

    @staticmethod
    def loads(value: Optional[str]) -> Any:
        if not value:
            return {}
        try:
            return json.loads(value)
        except Exception:
            return {}


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    password_hash = Column(String, nullable=False)
    role = Column(String, default="USER")
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))

    profile = relationship("UserProfile", back_populates="user", uselist=False, cascade="all, delete-orphan")


class UserProfile(Base):
    __tablename__ = "user_profile"

    user_id = Column(Integer, ForeignKey("users.id"), primary_key=True)
    birth_year = Column(Integer, nullable=True)
    education_level = Column(String, nullable=True)
    region = Column(String, nullable=True)
    interests_json = Column(Text, nullable=True)  # stores list
    last_mbti_code = Column(String, nullable=True)

    user = relationship("User", back_populates="profile")

    # Accesseurs pratiques pour (dé)sérialiser une liste
    @property
    def interests(self) -> list[str]:
        return JSONText.loads(self.interests_json) or []

    @interests.setter
    def interests(self, value: list[str]) -> None:
        self.interests_json = JSONText.dumps(value)


class AssessmentResult(Base):
    __tablename__ = "assessment_result"

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False, index=True)
    type = Column(String, default="mbti")
    scores_json = Column(Text, nullable=False)
    result_code = Column(String, nullable=False)
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))


class Occupation(Base):
    __tablename__ = "occupations"

    id = Column(Integer, primary_key=True)
    title = Column(String, nullable=False, index=True)
    industry = Column(String, nullable=True, index=True)
    skills_json = Column(Text, nullable=True)
    softskills_json = Column(Text, nullable=True)
    tags_json = Column(Text, nullable=True)

    def as_dict(self) -> dict[str, Any]:
        return {
            "id": self.id,
            "title": self.title,
            "industry": self.industry,
            "skills": JSONText.loads(self.skills_json) or [],
            "softskills": JSONText.loads(self.softskills_json) or [],
            "tags": JSONText.loads(self.tags_json) or [],
        }


class PathwayTemplate(Base):
    __tablename__ = "pathway_templates"

    id = Column(Integer, primary_key=True)
    occupation_id = Column(Integer, ForeignKey("occupations.id"), nullable=False)
    steps_json = Column(Text, nullable=True)
    resources_json = Column(Text, nullable=True)


class PersonalizedPlan(Base):
    __tablename__ = "personalized_plans"

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False, index=True)
    occupation_id = Column(Integer, ForeignKey("occupations.id"), nullable=False)
    plan_text = Column(Text, nullable=False)
    generated_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))
    unlocked = Column(Boolean, default=False)


class EventAudit(Base):
    __tablename__ = "events_audit"

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=True, index=True)
    event_type = Column(String, nullable=False)
    payload_json = Column(Text, nullable=True)
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))
