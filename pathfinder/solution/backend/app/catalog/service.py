"""Catalog services: search, get by id, and seed utilities."""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Iterable
from sqlalchemy.orm import Session
from sqlalchemy import or_

from app.db.models import Occupation, PathwayTemplate


DATA_DIR = Path(__file__).resolve().parent / "data"


def ensure_seed_data(db: Session) -> None:
    """Seed the DB with bundled data if the catalog is empty."""
    if db.query(Occupation).count() > 0:
        return
    occ_path = DATA_DIR / "occupations.json"
    path_path = DATA_DIR / "pathways.json"
    res_path = DATA_DIR / "resources.json"
    if occ_path.exists():
        with occ_path.open("r", encoding="utf-8") as f:
            occupations = json.load(f)
        for item in occupations:
            db.add(
                Occupation(
                    title=item["title"],
                    industry=item.get("industry"),
                    skills_json=json.dumps(item.get("skills", [])),
                    softskills_json=json.dumps(item.get("softskills", [])),
                    tags_json=json.dumps(item.get("tags", [])),
                )
            )
        db.commit()
    # Pathways (optional in MVP)
    if path_path.exists():
        with path_path.open("r", encoding="utf-8") as f:
            pathways = json.load(f)
        for p in pathways:
            db.add(
                PathwayTemplate(
                    occupation_id=int(p["occupation_id"]),
                    steps_json=json.dumps(p.get("steps", [])),
                    resources_json=json.dumps(p.get("resources", [])),
                )
            )
        db.commit()
    # Resources file is used by plans, kept as static JSON read at runtime.


def search_occupations(db: Session, search: str | None = None, industry: str | None = None, limit: int = 20) -> list[dict[str, Any]]:
    """Search occupations with optional text and industry filters."""
    q = db.query(Occupation)
    if search:
        s = f"%{search.lower()}%"
        q = q.filter(
            or_(Occupation.title.ilike(s), Occupation.industry.ilike(s), Occupation.tags_json.ilike(s))
        )
    if industry:
        q = q.filter(Occupation.industry.ilike(f"%{industry}%"))
    q = q.limit(limit)
    return [o.as_dict() for o in q.all()]


def get_occupation(db: Session, occ_id: int) -> dict[str, Any] | None:
    """Return a single occupation as dict or None."""
    o = db.query(Occupation).get(occ_id)
    return o.as_dict() if o else None


def load_resources() -> list[dict[str, Any]]:
    """Load resources catalog from JSON."""
    res_path = DATA_DIR / "resources.json"
    if res_path.exists():
        with res_path.open("r", encoding="utf-8") as f:
            return json.load(f)
    return []

