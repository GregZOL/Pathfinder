# parts/certifications.py
"""Sélection aléatoire mais compréhensible des certifications d’un profil."""

import random
from typing import List

from dictionaries import certifications_by_industry
from utils.core import weighted_choice


def pick_certifications(industry: str) -> List[str]:
    """Renvoie une petite liste de certificats pertinents pour un secteur donné."""

    certificats_possibles = certifications_by_industry.get(industry, [])
    if not certificats_possibles:
        return []

    # Les profils n’ont pas toujours des certificats, on laisse donc une chance de zéro.
    nombre_souhaite = random.choice([0, 1, 2, 2, 3])
    if nombre_souhaite == 0:
        return []

    certificats_retenus: List[str] = []
    liste_travail = certificats_possibles[:]

    while liste_travail and len(certificats_retenus) < nombre_souhaite:
        choix = weighted_choice(liste_travail)
        certificats_retenus.append(choix)
        liste_travail = [(libelle, poids) for libelle, poids in liste_travail if libelle != choix]

    return certificats_retenus
