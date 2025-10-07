from __future__ import annotations

from typing import Dict, List, Optional
from pydantic import BaseModel, Field


class UserConstraints(BaseModel):
    """
    But / Utilité :
        Contraintes d'orientation (ex. études maximales, mobilité, horaires), utilisées pour orienter recommandations.

    Conditions d'utilisation (préconditions) :
        Champs optionnels; valeurs interprétées heuristiquement.

    Entrées :
        max_study_years (int|None) : durée d'études max souhaitée.
        mobility (str|None)       : préférence de mobilité (locale/nationale/remote).
        schedule (str|None)       : préférence horaires (temps plein/partiel).

    Sorties :
        UserConstraints : objet directement inclus dans UserProfileIn.

    Effets de bord :
        Aucun.

    Exceptions :
        Aucune spécifique.
    """
    max_study_years: Optional[int] = Field(default=None)
    mobility: Optional[str] = Field(default=None)
    schedule: Optional[str] = Field(default=None)


class UserProfileIn(BaseModel):
    """
    But / Utilité :
        Modèle d'entrée principal pour lancer une analyse. Capture MBTI simplifié, centres d'intérêt, auto-évaluation, et contraintes.

    Conditions d'utilisation (préconditions) :
        Les listes peuvent être vides; l'analyse fonctionnera en mode dégradé.

    Entrées :
        mbti_axes (Dict[str, float]) : scores par axe (EI, SN, TF, JP) ∈ [-1,1] si disponible.
        interests (List[str])        : centres d'intérêt clés.
        skills_self (Dict[str, int]) : auto-évaluation de compétences (1..5).
        constraints (UserConstraints) : contraintes utilisateur.
        free_text (str|None)         : texte libre (optionnel) pour contextualiser (ex: projet d'études).

    Sorties :
        UserProfileIn : consommé par AnalysisService.run.

    Effets de bord :
        Aucun.

    Exceptions :
        Aucune spécifique.
    """
    mbti_axes: Dict[str, float] = Field(default_factory=dict)
    interests: List[str] = Field(default_factory=list)
    skills_self: Dict[str, int] = Field(default_factory=dict)
    constraints: UserConstraints = Field(default_factory=UserConstraints)
    free_text: Optional[str] = Field(default=None)


class AnalysisOptions(BaseModel):
    """
    But / Utilité :
        Options d'analyse (vues activées, pondérations, top_k).

    Conditions d'utilisation (préconditions) :
        Les poids doivent sommer ~1.0; sinon normalisation interne.

    Entrées :
        views (List[str])        : sous-ensembles de vues (profile_text|skills|industries).
        weights (Dict[str,float]) : pondérations par vue.
        top_k (int)              : nombre de correspondances attendues (par défaut 25).

    Sorties :
        AnalysisOptions : objet passé à SimilarityService.

    Effets de bord :
        Aucun.

    Exceptions :
        Aucune spécifique.
    """
    views: List[str] = Field(default_factory=lambda: ["profile_text", "skills", "industries"])
    weights: Dict[str, float] = Field(default_factory=lambda: {"profile_text": 0.5, "skills": 0.3, "industries": 0.2})
    top_k: int = 25

