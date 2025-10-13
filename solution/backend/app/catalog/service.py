"""Catalogue métiers: semer, chercher, charger.

A quoi ça sert:
- Fournir une base de métiers avec quelques champs pratiques (title,
  industry, skills...).

Comment ça marche:
- Au lancement, si la table est vide, on charge des JSON embarqués.
- On propose une recherche simple par texte/industrie.
- On expose des utilitaires pour récupérer un métier et des ressources.

Résultat attendu:
- Une base minimale qui répond vite et sans dépendances compliquées.
"""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Iterable
from sqlalchemy.orm import Session
from sqlalchemy import or_

from app.db.models import Occupation, PathwayTemplate


DATA_DIR = Path(__file__).resolve().parent / "data"


def ensure_seed_data(db: Session) -> None:
    """Sème la DB avec des données embarquées.

    A quoi ça sert: avoir de quoi jouer même sur une base vide.
    Comment ça marche: si `occupations` est vide, on charge les JSON
    livrés avec le code (occupations, pathways).
    Résultat attendu: quelques métiers prêts à l'emploi.
    """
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
    """Recherche d'occupations.

    A quoi ça sert: lister quelques métiers.
    Comment ça marche: filtre texte (title/industry/tags) + industrie.
    Résultat attendu: une liste de dicts.
    """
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
    """Charge une occupation.

    A quoi ça sert: afficher le détail d'un métier.
    Comment ça marche: simple get par id et conversion dict.
    Résultat attendu: dict ou None.
    """
    o = db.get(Occupation, occ_id)
    return o.as_dict() if o else None


from functools import lru_cache


@lru_cache(maxsize=1)
def load_resources() -> list[dict[str, Any]]:
    """Ressources pédagogiques (JSON statique).

    A quoi ça sert: enrichir un plan avec quelques liens utiles.
    Comment ça marche: on lit un fichier JSON local une fois, puis cache.
    Résultat attendu: liste (peut être vide si le fichier n'existe pas).
    """
    res_path = DATA_DIR / "resources.json"
    if res_path.exists():
        with res_path.open("r", encoding="utf-8") as f:
            return json.load(f)
    return []
