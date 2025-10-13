# utils/bridges.py
"""Ponts entre les grandes tables de données et nos fonctions de génération."""

from typing import Dict, List, Tuple

from dictionaries import (
    MAIL_PROVIDERS,
    SKILLS_BY_INDUSTRY,
    companies_by_industry_country,
    diplomes,
    industries_reference,
    intl_fr_by_country,
    job_titles_by_industry,
    project_templates,
    schools,
)


INDUSTRIES: List[str] = list(industries_reference.keys())
SCHOOLS_FR: List[str] = [nom for _domaine, contenu in schools.items() for (nom, _ville, _pays) in contenu]
SCHOOLS_CITY_COUNTRY: Dict[str, Tuple[str, str]] = {
    nom: (ville, pays)
    for _domaine, contenu in schools.items()
    for (nom, ville, pays) in contenu
}
DEGREES: List[str] = [libelle for _dom, contenu in diplomes.items() for (libelle, _duree, _type) in contenu]


INDUSTRY_TO_STUDY_DOMAINS: Dict[str, List[str]] = {
    "tech": ["tech", "cybersecurite"],
    "finance": ["finance", "commerce"],
    "consulting": ["commerce", "tech", "finance"],
    "industry": ["energie", "tech", "commerce"],
    "creative_media": ["commerce"],
    "public_ngo": ["commerce", "sante"],
    "academia_research": ["sante", "tech"],
    "luxury_retail_hospitality": ["commerce"],
    "healthcare_life_sciences": ["sante"],
    "green_energy_sustainability": ["energie", "tech"],
}


def _recuperer_ecoles(secteur: str) -> List[Tuple[str, str, str]]:
    domaines = INDUSTRY_TO_STUDY_DOMAINS.get(secteur, [])
    resultat: List[Tuple[str, str, str]] = []
    for domaine in domaines:
        resultat.extend(schools.get(domaine, []))
    if resultat:
        return resultat
    return [entree for contenu in schools.values() for entree in contenu]


def _recuperer_diplomes(secteur: str) -> List[Tuple[str, int, str]]:
    domaines = INDUSTRY_TO_STUDY_DOMAINS.get(secteur, [])
    if secteur in {"public_ngo", "academia_research", "healthcare_life_sciences"}:
        domaines = list(dict.fromkeys(domaines + ["sciences_humaines_sante", "sante"]))
    resultat: List[Tuple[str, int, str]] = []
    for domaine in domaines:
        resultat.extend(diplomes.get(domaine, []))
    if resultat:
        return resultat
    return [entree for contenu in diplomes.values() for entree in contenu]


SCHOOLS_BY_INDUSTRY: Dict[str, List[Tuple[str, str, str]]] = {
    secteur: _recuperer_ecoles(secteur) for secteur in INDUSTRIES
}
DEGREES_BY_INDUSTRY: Dict[str, List[Tuple[str, int, str]]] = {
    secteur: _recuperer_diplomes(secteur) for secteur in INDUSTRIES
}


JOB_TITLES_BY_INDUSTRY: Dict[str, List[str]] = {
    secteur: [titre for titre, _poids in couples]
    for secteur, couples in job_titles_by_industry.items()
}
COMPANIES_BY_INDUSTRY: Dict[str, List[str]] = {
    secteur: [entreprise for _pays, couples in repartition.items() for (entreprise, _poids) in couples]
    for secteur, repartition in companies_by_industry_country.items()
}

COMPANIES_BY_INDUSTRY_COUNTRY = companies_by_industry_country
PROJECTS_BY_INDUSTRY = project_templates
SKILLS_BY_INDUSTRY_FLAT = SKILLS_BY_INDUSTRY


RELOCATION_CITIES: List[Tuple[str, str, str]] = []
for pays, meta in intl_fr_by_country.items():
    for ville, poids in meta.get("cities", {}).items():
        RELOCATION_CITIES.extend([(ville, "", pays)] * max(1, int(poids * 100)))


INTERNATIONAL_CITY_CHOICES: Dict[str, List[Tuple[str, str, str]]] = {
    pays: [
        (ville, "", pays)
        for ville, poids in meta.get("cities", {}).items()
        for _ in range(max(1, int(poids * 100)))
    ]
    or [(pays, "", pays)]
    for pays, meta in intl_fr_by_country.items()
}


EMAIL_PROVIDERS: List[str] = [domain for (domain, _w) in MAIL_PROVIDERS.get("public", [])] or [
    "gmail.com",
    "outlook.com",
    "yahoo.com",
]
