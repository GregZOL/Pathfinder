# parts/education.py
"""Fonctions très commentées pour imaginer la scolarité d’un profil fictif."""

import random
from typing import Dict, List

from config import EDU_END_BUFFER_YEARS, EDU_MAX_OVER_TODAY, EDU_START_YEAR_MIN
from utils.core import add_months, random_iso_date, slugify_ascii
from utils.bridges import DEGREES_BY_INDUSTRY, SCHOOLS_BY_INDUSTRY


def _trouver_ecoles(industry: str) -> List[tuple]:
    """Retourne toutes les écoles qui ont du sens pour le secteur demandé."""

    epreuves = SCHOOLS_BY_INDUSTRY.get(industry)
    if epreuves:
        return epreuves
    return [item for contenu in SCHOOLS_BY_INDUSTRY.values() for item in contenu]


def _trouver_diplomes(industry: str) -> List[tuple]:
    """Retourne les diplômes adaptés à un secteur (ou tous par défaut)."""

    diplomes = DEGREES_BY_INDUSTRY.get(industry)
    if diplomes:
        return diplomes
    return [item for contenu in DEGREES_BY_INDUSTRY.values() for item in contenu]


def _choisir_ecole_reference(ecoles: List[tuple], ville: str, pays: str) -> List[tuple]:
    """Filtre les écoles qui se trouvent dans le lieu indiqué."""

    premier_filtre = [info for info in ecoles if info[1].lower() == ville.lower() and info[2].lower() == pays.lower()]
    if premier_filtre:
        return premier_filtre

    second_filtre = [info for info in ecoles if info[2].lower() == pays.lower()]
    if second_filtre:
        return second_filtre

    return ecoles


def _determiner_duree(degree_label: str, base_duration_years: int) -> int:
    """Petit calcul naïf pour décider de la durée du cursus."""

    duree = base_duration_years or 2
    est_ingenieur = "ingenieur" in slugify_ascii(degree_label)
    if est_ingenieur and duree < 3:
        return random.choice([3, 5])
    if not est_ingenieur:
        return random.choice([1, 2, duree])
    return duree


def build_education(person_id: int, industry: str, preferred_city: str, preferred_country: str) -> List[Dict]:
    """Fabrique une ou deux entrées d’études pour un profil."""

    ecoles_disponibles = _trouver_ecoles(industry)
    diplomes_disponibles = _trouver_diplomes(industry)

    candidats_principaux = _choisir_ecole_reference(ecoles_disponibles, preferred_city, preferred_country)

    parcours: List[Dict] = []
    nombre_etapes = random.choice([1, 2])
    annee_courante = random.randint(EDU_START_YEAR_MIN, EDU_MAX_OVER_TODAY.year - EDU_END_BUFFER_YEARS)

    for index in range(nombre_etapes):
        if index == 0:
            nom_ecole, ville, pays = random.choice(candidats_principaux)
        else:
            mobilite = random.random() < 0.35
            plateau = ecoles_disponibles if mobilite else candidats_principaux
            nom_ecole, ville, pays = random.choice(plateau)

        libelle_diplome, duree_base, type_diplome = random.choice(diplomes_disponibles)
        date_debut = random_iso_date(annee_courante, annee_courante)
        duree = _determiner_duree(libelle_diplome, duree_base)
        date_fin = add_months(date_debut, duree * 12)

        if date_fin > EDU_MAX_OVER_TODAY:
            date_fin = EDU_MAX_OVER_TODAY.replace(day=1)

        parcours.append(
            {
                "person_id": person_id,
                "school": nom_ecole,
                "degree": libelle_diplome,
                "degree_type": type_diplome,
                "start_date": date_debut.isoformat(),
                "end_date": date_fin.isoformat(),
                "city": ville,
                "region": "",
                "country": pays,
            }
        )

        annee_courante = date_fin.year + random.choice([0, 1])
        if annee_courante > EDU_MAX_OVER_TODAY.year - 1:
            break

    return parcours
