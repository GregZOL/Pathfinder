# parts/experiences.py
"""Création d’un historique d’expériences professionnelles simple à comprendre."""

import random
from datetime import date
from typing import Dict, List, Optional, Tuple

from config import CURRENT_ROLE_OPEN_PROB, MIN_TOTAL_EXPERIENCE_MONTHS
from utils.core import add_months, pick_french_city
from utils.bridges import (
    COMPANIES_BY_INDUSTRY,
    COMPANIES_BY_INDUSTRY_COUNTRY,
    INTERNATIONAL_CITY_CHOICES,
    JOB_TITLES_BY_INDUSTRY,
)


def _choisir_ville(country: str, ville_secours: str, pays_secours: str) -> Tuple[str, str, str]:
    """Trouve une ville dans le pays demandé ou retombe sur le plan B."""

    if country.lower() == "france":
        return pick_french_city()

    villes = INTERNATIONAL_CITY_CHOICES.get(country)
    if villes:
        return random.choice(villes)

    return ville_secours, "", country or pays_secours


def _choisir_entreprise(industry: str, country: str) -> str:
    """Donne une entreprise plausible selon le secteur et le pays."""

    entreprises_pays = COMPANIES_BY_INDUSTRY_COUNTRY.get(industry, {})
    if country in entreprises_pays and entreprises_pays[country]:
        pool = entreprises_pays[country]
        total = sum(poids for _nom, poids in pool) or 1.0
        tirage = random.random() * total
        cumul = 0.0
        for nom, poids in pool:
            cumul += poids
            if tirage <= cumul:
                return nom

    alternatives = COMPANIES_BY_INDUSTRY.get(industry, [])
    if alternatives:
        return random.choice(alternatives)

    return "Company"


def build_experiences(
    person_id: int,
    industry: str,
    start_after_date: date,
    home_city: str,
    home_country: str,
    mobility_level: float = 0.3,
    relocate: bool = False,
    *,
    min_total_experience_months: int = MIN_TOTAL_EXPERIENCE_MONTHS,
) -> List[Dict]:
    """Assemble un parcours professionnel cohérent."""

    parcours: List[Dict] = []
    curseur_depart = add_months(start_after_date, random.choice([0, 0, 3, 6]))
    total_acquis = 0

    pays_possibles = list(COMPANIES_BY_INDUSTRY_COUNTRY.get(industry, {}).keys())
    if home_country not in pays_possibles:
        pays_possibles.append(home_country)

    localisation_courante: Optional[Tuple[str, str, str]] = None

    while total_acquis < min_total_experience_months:
        if not parcours:
            pays_cible = home_country
            if relocate and pays_possibles:
                autres = [p for p in pays_possibles if p.lower() != home_country.lower()]
                if autres and random.random() < 0.6:
                    pays_cible = random.choice(autres)
            ville, region, pays = _choisir_ville(pays_cible, home_city, home_country)
        else:
            if random.random() < mobility_level and pays_possibles:
                pays_cible = random.choice(pays_possibles)
            else:
                pays_cible = localisation_courante[2] if localisation_courante else home_country

            if localisation_courante and localisation_courante[2].lower() == pays_cible.lower():
                ville, region, pays = localisation_courante
            else:
                ville_secours = localisation_courante[0] if localisation_courante else home_city
                ville, region, pays = _choisir_ville(pays_cible, ville_secours, home_country)

        entreprise = _choisir_entreprise(industry, pays)
        titres = JOB_TITLES_BY_INDUSTRY.get(industry, [])
        intitule = random.choice(titres) if titres else "Professional"

        type_contrat = "Full-time"
        if not parcours and random.random() < 0.35:
            type_contrat = random.choice(["Internship", "Apprenticeship"])

        duree = random.choice([12, 12, 18, 24, 24, 36, 48])
        if type_contrat != "Full-time":
            duree = random.choice([3, 6, 9, 12])

        date_debut = curseur_depart
        date_fin = add_months(date_debut, duree)

        encore_ouvert = (
            total_acquis + duree >= min_total_experience_months
            or date.today().year - date_debut.year <= 3
        ) and random.random() < CURRENT_ROLE_OPEN_PROB

        parcours.append(
            {
                "person_id": person_id,
                "company": entreprise,
                "title": intitule,
                "industry": industry,
                "start_date": date_debut.isoformat(),
                "end_date": "" if encore_ouvert else date_fin.isoformat(),
                "role_type": type_contrat,
                "city": ville,
                "region": region,
                "country": pays,
                "duration_months": duree,
            }
        )

        total_acquis += duree

        if encore_ouvert:
            break

        curseur_depart = date_fin
        localisation_courante = (ville, region, pays)

        if curseur_depart > date.today():
            break

    mois_compteurs = 0
    for experience in parcours:
        if experience["end_date"]:
            debut = experience["start_date"].split("-")
            fin = experience["end_date"].split("-")
            sd_y, sd_m = int(debut[0]), int(debut[1])
            ed_y, ed_m = int(fin[0]), int(fin[1])
            mois_compteurs += (ed_y - sd_y) * 12 + (ed_m - sd_m)
        else:
            mois_compteurs += experience["duration_months"]

    if mois_compteurs < min_total_experience_months:
        pays_cible = localisation_courante[2] if localisation_courante else home_country
        entreprise = _choisir_entreprise(industry, pays_cible)
        titres = JOB_TITLES_BY_INDUSTRY.get(industry, [])
        intitule = random.choice(titres) if titres else "Professional"
        date_debut = curseur_depart
        besoin = min_total_experience_months - mois_compteurs
        duree = max(12, min(48, besoin))
        date_fin = add_months(date_debut, duree)
        ville, region, pays = localisation_courante or (home_city, "", home_country)

        parcours.append(
            {
                "person_id": person_id,
                "company": entreprise,
                "title": intitule,
                "industry": industry,
                "start_date": date_debut.isoformat(),
                "end_date": "" if random.random() < 0.5 else date_fin.isoformat(),
                "role_type": "Full-time",
                "city": ville,
                "region": region,
                "country": pays,
                "duration_months": duree,
            }
        )

    return parcours
