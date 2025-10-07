from __future__ import annotations

from typing import List, Dict, Optional
from pydantic import BaseModel, Field


class Experience(BaseModel):
    """
    But / Utilité :
        Décrit une expérience professionnelle clé d'un profil (structurée).

    Conditions d'utilisation (préconditions) :
        Champs libres; certaines valeurs peuvent être manquantes.

    Entrées :
        company (str)           : entreprise.
        title (str)             : titre de poste.
        industry (str|None)     : secteur associé.
        start_date (str)        : date ISO YYYY-MM-DD.
        end_date (str|None)     : date ISO ou vide si en cours.
        role_type (str|None)    : type de contrat.
        city (str|None)
        region (str|None)
        country (str|None)
        duration_months (int|None)
        description (str|None)  : descriptif libre.

    Sorties :
        Experience : inclus dans LinkedInProfileIn.

    Effets de bord :
        Aucun.

    Exceptions :
        Aucune.
    """
    company: Optional[str] = None
    title: Optional[str] = None
    industry: Optional[str] = None
    start_date: Optional[str] = None
    end_date: Optional[str] = None
    role_type: Optional[str] = None
    city: Optional[str] = None
    region: Optional[str] = None
    country: Optional[str] = None
    duration_months: Optional[int] = None
    description: Optional[str] = None


class Education(BaseModel):
    """
    But / Utilité :
        Décrit une entrée d'éducation (école, diplôme, dates, lieu).

    Conditions d'utilisation (préconditions) :
        Champs string ISO pour les dates.

    Entrées :
        school (str)          : établissement.
        degree (str)          : libellé du diplôme.
        degree_type (str|None): type/catégorie de diplôme.
        start_date (str)      : ISO date.
        end_date (str)        : ISO date.
        city/region/country   : localisation.

    Sorties :
        Education

    Effets de bord :
        Aucun.

    Exceptions :
        Aucune.
    """
    school: Optional[str] = None
    degree: Optional[str] = None
    degree_type: Optional[str] = None
    start_date: Optional[str] = None
    end_date: Optional[str] = None
    city: Optional[str] = None
    region: Optional[str] = None
    country: Optional[str] = None


class Language(BaseModel):
    """
    But / Utilité :
        Décrit une langue pratiquée avec son niveau.

    Conditions d'utilisation (préconditions) :
        Valeurs libres.

    Entrées :
        language (str)
        level (str)

    Sorties :
        Language

    Effets de bord :
        Aucun.

    Exceptions :
        Aucune.
    """
    language: Optional[str] = None
    level: Optional[str] = None


class LinkedInProfileIn(BaseModel):
    """
    But / Utilité :
        Schéma minimal d'un profil LinkedIn pseudonymisé pour ingestion.

    Conditions d'utilisation (préconditions) :
        `profile_id` doit être unique au sein du dépôt.

    Entrées :
        profile_id (str)               : identifiant unique.
        headline (str|None)            : en‑tête.
        summary (str|None)             : résumé.
        experiences (List[Experience]) : expériences principales (structurées).
        skills (List[str])             : compétences clés.
        education (List[Education])    : formations (structurées).
        industries (List[str])         : secteurs.
        languages (List[Language])     : langues (avec niveau).
        location_region (str|None)     : région.

    Sorties :
        LinkedInProfileIn : utilisé pour la constitution de l'index.

    Effets de bord :
        Aucun.

    Exceptions :
        Aucune.
    """
    profile_id: str
    headline: Optional[str] = None
    summary: Optional[str] = None
    experiences: List[Experience] = Field(default_factory=list)
    skills: List[str] = Field(default_factory=list)
    education: List[Education] = Field(default_factory=list)
    industries: List[str] = Field(default_factory=list)
    languages: List[Language] = Field(default_factory=list)
    location_region: Optional[str] = None
