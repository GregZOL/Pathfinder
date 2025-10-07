from __future__ import annotations

from typing import List, Dict, Optional
from pydantic import BaseModel, Field


class Experience(BaseModel):
    """
    But / Utilité :
        Décrit une expérience professionnelle clé d'un profil.

    Conditions d'utilisation (préconditions) :
        Champs libres; certaines valeurs peuvent être manquantes.

    Entrées :
        title (str)      : titre du poste.
        description (str): descriptif libre.

    Sorties :
        Experience : inclus dans LinkedInProfileIn.

    Effets de bord :
        Aucun.

    Exceptions :
        Aucune.
    """
    title: Optional[str] = None
    description: Optional[str] = None


class LinkedInProfileIn(BaseModel):
    """
    But / Utilité :
        Schéma minimal d'un profil LinkedIn pseudonymisé pour ingestion.

    Conditions d'utilisation (préconditions) :
        `profile_id` doit être unique au sein du dépôt.

    Entrées :
        profile_id (str)             : identifiant unique.
        headline (str|None)          : en‑tête.
        summary (str|None)           : résumé.
        experiences (List[Experience]): expériences principales.
        skills (List[str])           : compétences.
        education (List[str])        : formations.
        industries (List[str])       : secteurs.
        languages (List[str])        : langues.
        location_region (str|None)   : région.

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
    education: List[str] = Field(default_factory=list)
    industries: List[str] = Field(default_factory=list)
    languages: List[str] = Field(default_factory=list)
    location_region: Optional[str] = None

