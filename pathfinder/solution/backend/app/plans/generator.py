"""Plan generation utilities based on a simple Jinja2 template.

Rules may adjust content based on profile, region, and MBTI traits.
"""
from __future__ import annotations

from datetime import datetime
from pathlib import Path
from typing import Any

from jinja2 import Environment, FileSystemLoader, select_autoescape


TEMPLATES_DIR = Path(__file__).resolve().parent / "templates"
env = Environment(
    loader=FileSystemLoader(str(TEMPLATES_DIR)),
    autoescape=select_autoescape([]),  # raw markdown
)


def apply_rules(context: dict[str, Any]) -> None:
    """Apply simple rules to adjust plan content.

    - If education_level == "Terminale" add note about Parcoursup/alternance.
    - If region == "IDF" add a local resource.
    - If MBTI contains 'N', add a creativity/conceptualization resource hint.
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


def generate_plan(user: dict, occupation: dict, mbti_code: str, resources: list[dict], profile: dict | None = None) -> str:
    """Render a personalized plan markdown based on the template and rules."""
    tmpl = env.get_template("plan.md.j2")
    context = {
        "user": user,
        "occupation": occupation,
        "mbti": mbti_code,
        "now": datetime.utcnow().date().isoformat(),
        "steps": occupation.get("steps", []),
        "resources": resources[:5],
        "profile": profile or {},
        "notes": [],
    }
    apply_rules(context)
    return tmpl.render(**context)

