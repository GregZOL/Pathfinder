# parts/skills.py
"""Sélectionne quelques compétences pour un profil donné."""

import random
from typing import List

from dictionaries import SKILLS_BY_INDUSTRY


def pick_skills(industry: str) -> List[str]:
    """Retourne entre 5 et 8 compétences en lien avec le secteur."""

    competences = SKILLS_BY_INDUSTRY.get(industry, [])
    if not competences:
        return []

    nombre = random.randint(5, min(8, len(competences)))
    return random.sample(competences, nombre)
