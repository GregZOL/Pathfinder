"""Génération de plan en Markdown (simple et lisible).

A quoi ça sert:
- Produire un petit plan d'action qu'on peut copier/coller facilement,
  avec des étapes et quelques ressources.

Comment ça marche:
- On remplit une template Jinja2 avec le contexte utilisateur/métier et
  on applique 2–3 règles très simples (région, niveau d'études, MBTI).

Résultat attendu:
- Une chaîne Markdown qui tient la route pour un premier jet.
"""
from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from jinja2 import Environment, FileSystemLoader, select_autoescape


TEMPLATES_DIR = Path(__file__).resolve().parent / "templates"
env = Environment(
    loader=FileSystemLoader(str(TEMPLATES_DIR)),
    autoescape=select_autoescape([]),  # raw markdown
)


def apply_rules(context: dict[str, Any]) -> None:
    """Règles maison très basiques.

    A quoi ça sert: personnaliser un peu sans usine à gaz.
    Comment ça marche: on regarde 2–3 champs du profil et on ajoute
    quelques remarques ou ressources.
    Résultat attendu: contexte légèrement enrichi.
    """
    profile = context.get("profile", {})
    resources = context.get("resources", [])
    mbti = context.get("mbti", "")

    edu = (profile.get("education_level") or "").lower()
    region = (profile.get("region") or "").upper()

    if edu == "terminale":
        context.setdefault("notes", []).append(
            "Pense à Parcoursup/alternance pour accélérer l'accès au terrain."
        )
    if region == "IDF":
        resources.append({"title": "La Plateforme Paris", "url": "https://www.laplateforme.io/"})
    if "N" in mbti:
        resources.append({"title": "Atelier créativité", "url": "https://www.ideou.com/"})
    context["resources"] = resources[:5]


def generate_plan(
    user: dict,
    occupation: dict,
    mbti_code: str,
    resources: list[dict],
    profile: dict | None = None,
    insights: dict | None = None,
) -> str:
    """Génère le Markdown final.

    A quoi ça sert: fournir le texte que l'API renverra.
    Comment ça marche: on prépare le contexte, on applique les règles,
      on rend la template.
    Résultat attendu: une chaîne .md.
    """
    tmpl = env.get_template("plan.md.j2")
    analysis = insights or {}
    context = {
        "user": user,
        "occupation": occupation,
        "mbti": mbti_code,
        "now": datetime.now(timezone.utc).date().isoformat(),
        "steps": occupation.get("steps", []),
        "resources": resources[:5],
        "profile": profile or {},
        "notes": [],
        "analysis": analysis,
        "matches": analysis.get("matches", []),
        "studies": analysis.get("recommended_studies", []),
        "companies": analysis.get("recommended_companies", []),
        "estimated_cost": analysis.get("estimated_cost"),
    }
    apply_rules(context)
    return tmpl.render(**context)
