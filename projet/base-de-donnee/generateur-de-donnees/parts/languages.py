# parts/languages.py
"""Distribution très simple des langues parlées avec des commentaires explicites."""

import random
from typing import List, Optional, Tuple

from dictionaries import languages_mastery


def _deviner_langue_secondaire(country_hint: Optional[str]) -> str:
    """Devine une langue à proposer en fonction d’un pays."""

    if country_hint in ("Germany", "Switzerland", "Austria"):
        return "German"
    if country_hint in ("Spain",):
        return "Spanish"
    if country_hint in ("Italy",):
        return "Italian"
    if country_hint in ("Portugal",):
        return "Portuguese"
    if country_hint in ("Netherlands", "Belgium", "Luxembourg"):
        return "Dutch"
    if country_hint in ("Morocco", "Algeria", "Tunisia", "United Arab Emirates"):
        return "Arabic"
    if country_hint in ("China",):
        return "Chinese (Mandarin)"
    if country_hint in ("Japan",):
        return "Japanese"

    langues_disponibles = [langue for langue in languages_mastery if langue not in ("French", "English")]
    return random.choice(langues_disponibles)


def pick_languages(country_hint: Optional[str] = None) -> List[Tuple[str, str]]:
    """Retourne une liste de langues parlées par le profil."""

    niveaux_anglais = ["B2", "B2", "C1", "C1", "C2", "B1"]
    niveaux_autres = ["A2", "B1", "B2", "B1", "B2"]

    langues = [("French", "Native"), ("English", random.choice(niveaux_anglais))]

    if random.random() < 0.45:
        langue_supplementaire = _deviner_langue_secondaire(country_hint)
        langues.append((langue_supplementaire, random.choice(niveaux_autres)))

    return langues
