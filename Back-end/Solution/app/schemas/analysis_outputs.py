from __future__ import annotations

from typing import List, Dict, Optional
from pydantic import BaseModel, Field


class FeatureContribution(BaseModel):
    """
    But / Utilité :
        Décrit une contribution au score (skill commune/manquante, industrie partagée, etc.).

    Conditions d'utilisation (préconditions) :
        Valeurs descriptives, non normalisées.

    Entrées :
        kind (str)        : type de feature (common_skill|missing_skill|industry_match...).
        value (str)       : libellé de la feature.
        weight (float)    : importance relative ∈ [0,1].

    Sorties :
        FeatureContribution : inclus dans Match.features_contributives.

    Effets de bord :
        Aucun.

    Exceptions :
        Aucune.
    """
    kind: str
    value: str
    weight: float = 0.0


class Match(BaseModel):
    """
    But / Utilité :
        Représente un profil de référence similaire et son score agrégé.

    Conditions d'utilisation (préconditions) :
        score normalisé ∈ [0,1].

    Entrées :
        profile_id (str)                    : identifiant du profil.
        score (float)                       : score de similarité.
        per_view (Dict[str, float])         : scores par vue.
        features_contributives (List[FeatureContribution]): liste des contributions.

    Sorties :
        Match : consommé par AnalysisResult.matches.

    Effets de bord :
        Aucun.

    Exceptions :
        Aucune.
    """
    profile_id: str
    score: float
    per_view: Dict[str, float] = Field(default_factory=dict)
    features_contributives: List[FeatureContribution] = Field(default_factory=list)


class RecommendedCareer(BaseModel):
    """
    But / Utilité :
        Proposition de métier/industrie avec score d'adéquation.

    Conditions d'utilisation (préconditions) :
        score ∈ [0,1] (heuristique si données limitées).

    Entrées :
        title (str)      : intitulé métier (ou rôle type).
        industry (str)   : industrie liée.
        score (float)    : score global.
        reasons (List[str]) : raisons clés de la recommandation.

    Sorties :
        RecommendedCareer : inclus dans AnalysisResult.recommended_careers.

    Effets de bord :
        Aucun.

    Exceptions :
        Aucune.
    """
    title: str
    industry: str
    score: float
    reasons: List[str] = Field(default_factory=list)


class PathwayStep(BaseModel):
    """
    But / Utilité :
        Une étape dans le parcours individualisé (skill, action, délai).

    Conditions d'utilisation (préconditions) :
        Valeurs heuristiques.

    Entrées :
        description (str) : contenu de l'étape.
        timeframe (str)   : temporalité (ex: 2–4 semaines).
        resources (List[str]) : liens/ressources.

    Sorties :
        PathwayStep : inclus dans Pathway.

    Effets de bord :
        Aucun.

    Exceptions :
        Aucune.
    """
    description: str
    timeframe: str
    resources: List[str] = Field(default_factory=list)


class Pathway(BaseModel):
    """
    But / Utilité :
        Parcours d'apprentissage/action structuré.

    Conditions d'utilisation (préconditions) :
        Heuristique.

    Entrées :
        steps (List[PathwayStep]) : étapes ordonnées.

    Sorties :
        Pathway : inclus dans AnalysisResult.

    Effets de bord :
        Aucun.

    Exceptions :
        Aucune.
    """
    steps: List[PathwayStep] = Field(default_factory=list)


class AnalysisResult(BaseModel):
    """
    But / Utilité :
        Objet de sortie principal de l'API d'analyse.

    Conditions d'utilisation (préconditions) :
        Champs obligatoires non vides après exécution.

    Entrées :
        analysis_id (str)           : identifiant unique.
        matches (List[Match])       : top‑K profils similaires.
        recommended_careers (List[RecommendedCareer]) : propositions métiers/industries.
        pathway (Pathway)           : parcours individualisé initial.
        explanations (Dict[str, List[str]]) : explications structurées.

    Sorties :
        AnalysisResult : renvoyé par l'API et stocké.

    Effets de bord :
        Peut être persisté côté ResultsRepository.

    Exceptions :
        Aucune.
    """
    analysis_id: str
    matches: List[Match]
    recommended_careers: List[RecommendedCareer]
    pathway: Pathway
    explanations: Dict[str, List[str]] = Field(default_factory=dict)

