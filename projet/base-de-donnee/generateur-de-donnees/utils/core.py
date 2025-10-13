# utils/core.py
"""Petites fonctions utilitaires écrites de manière très accessible."""

import random
import re
import unicodedata
from calendar import monthrange
from datetime import date
from typing import List, Tuple

from dictionaries import cities_fr


def slugify_ascii(texte: str) -> str:
    """Transforme une phrase en texte simple utilisable dans une URL."""

    normalise = unicodedata.normalize("NFKD", texte)
    sans_accents = "".join(car for car in normalise if not unicodedata.combining(car))
    minuscules = sans_accents.lower()
    return re.sub(r"[^a-z0-9]+", "-", minuscules).strip("-")


def add_months(base: date, months: int) -> date:
    """Ajoute un nombre de mois à une date en gérant les dépassements d’année."""

    total = base.month - 1 + months
    annee = base.year + total // 12
    mois = total % 12 + 1
    jour = min(base.day, monthrange(annee, mois)[1])
    return date(annee, mois, jour)


def random_iso_date(year_min: int, year_max: int) -> date:
    """Génère une date aléatoire comprise entre deux années."""

    annee = random.randint(year_min, year_max)
    mois = random.randint(1, 12)
    jour = random.randint(1, monthrange(annee, mois)[1])
    return date(annee, mois, jour)


def weighted_choice(pairs: List[Tuple[str, float]]) -> str:
    """Pioche un élément en respectant des poids (probabilités)."""

    total = sum(poids for _libelle, poids in pairs)
    tirage = random.random() * total
    cumul = 0.0
    for libelle, poids in pairs:
        cumul += poids
        if tirage <= cumul:
            return libelle
    return pairs[-1][0]


CITIES_FR_LIST: List[Tuple[str, str, str, float]] = [
    (ville, infos["region"], "France", float(infos.get("weight", 0.01)))
    for ville, infos in cities_fr.items()
]


def pick_french_city() -> Tuple[str, str, str]:
    """Sélectionne une ville française en respectant les poids définis dans le dictionnaire."""

    total = sum(poids for (_ville, _region, _pays, poids) in CITIES_FR_LIST)
    tirage = random.random() * total
    cumul = 0.0
    for ville, region, pays, poids in CITIES_FR_LIST:
        cumul += poids
        if tirage <= cumul:
            return ville, region, pays

    dernier_ville, dernier_region, dernier_pays, _ = CITIES_FR_LIST[-1]
    return dernier_ville, dernier_region, dernier_pays
