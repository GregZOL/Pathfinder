# parts/projects.py
"""Gestion des projets mis en avant sur un profil, version très didactique."""

import random
import re
from typing import List

from dictionaries import PROJECT_FILLERS, project_templates


def render_project(template: str) -> str:
    """Remplace les mots-clés {placeholders} d’un projet par des exemples."""

    def remplacer(match):
        cle = match.group(1)
        if cle in PROJECT_FILLERS:
            return random.choice(PROJECT_FILLERS[cle])
        return cle

    return re.sub(r"\{(\w+)\}", remplacer, template)


def sample_projects(industry: str, level: str, n: int = 3) -> List[str]:
    """Sélectionne quelques projets plausibles pour un secteur donné."""

    gabarits_secteur = project_templates.get(industry, {})
    gabarits = gabarits_secteur.get(level.lower())
    if not gabarits:
        gabarits = [projet for listes in gabarits_secteur.values() for projet in listes]

    if not gabarits:
        return []

    if n <= len(gabarits):
        gabarits_choisis = random.sample(gabarits, n)
    else:
        gabarits_choisis = gabarits[:] + [random.choice(gabarits) for _ in range(n - len(gabarits))]

    return [render_project(modele) for modele in gabarits_choisis]


def level_from_months(total_months: int) -> str:
    """Transforme un total de mois d’expérience en niveau lisible."""

    annees = total_months / 12
    if annees < 2:
        return "junior"
    if annees < 5:
        return "mid"
    if annees < 8:
        return "senior"
    if annees < 12:
        return "manager"
    return "director"
