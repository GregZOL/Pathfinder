from __future__ import annotations

from fastapi import APIRouter, HTTPException
from uuid import uuid4
from ..schemas.analysis_inputs import UserProfileIn, AnalysisOptions
from ..schemas.analysis_outputs import AnalysisResult
from ..dependencies import (
    get_profiles_repo,
    get_results_repo,
    get_indexing_service,
)
from ..services.preprocessing_service import PreprocessingService
from ..services.embedding_service import EmbeddingService
from ..services.similarity_service import SimilarityService
from ..services.analysis_service import AnalysisService
from ..services.recommendation_service import RecommendationService
from ..services.explanation_service import ExplanationService
from ..services.pathway_service import PathwayService


router = APIRouter()


@router.post("/run", response_model=AnalysisResult)
def run_analysis(payload: UserProfileIn, options: AnalysisOptions | None = None) -> AnalysisResult:
    """
    But / Utilité :
        Lance le pipeline d'analyse complet pour un utilisateur: prétraitement → embeddings → similarités → recommandations → explications → parcours.

    Conditions d'utilisation (préconditions) :
        Un set minimal de profils de référence doit être ingéré et indexé, sinon les similarités seront vides.

    Entrées :
        payload (UserProfileIn) : données utilisateur (MBTI/centres d'intérêt/compétences/contraintes).
        options (AnalysisOptions|None) : configuration d'analyse (top_k, poids, vues).

    Sorties :
        AnalysisResult : résultat complet prêt pour consommation côté front/app.

    Effets de bord :
        Persiste le résultat (JSON) dans le dépôt de résultats.

    Exceptions :
        HTTPException(404) si aucun profil de référence n'est disponible.
    """
    profiles_repo = get_profiles_repo()  # profiles_repo: accès aux profils
    results_repo = get_results_repo()    # results_repo: persistance des résultats
    index_svc = get_indexing_service()   # index_svc: service d'indexation (plusieurs vues)

    profiles = profiles_repo.load_all()
    if not profiles:
        raise HTTPException(status_code=404, detail="Aucun profil de référence n'est disponible. Ingest nécessaire.")

    # Services (stateless)
    pre = PreprocessingService()
    emb = EmbeddingService()
    sim = SimilarityService()
    reco = RecommendationService()
    expl = ExplanationService()
    path = PathwayService()
    ana = AnalysisService(pre, emb, sim, reco, expl, path, index_svc)

    analysis_id = str(uuid4())  # analysis_id (str): id unique de l'analyse; utilisé par results_repo
    result = ana.run(analysis_id=analysis_id, user=payload, options=options, profiles=profiles)
    results_repo.save(result)
    return result


@router.get("/{analysis_id}", response_model=AnalysisResult)
def get_result(analysis_id: str) -> AnalysisResult:
    """
    But / Utilité :
        Récupère un résultat d'analyse stocké.

    Conditions d'utilisation (préconditions) :
        L'ID doit exister côté dépôt.

    Entrées :
        analysis_id (str): identifiant unique.

    Sorties :
        AnalysisResult : résultat précédemment calculé.

    Effets de bord :
        Aucun.

    Exceptions :
        HTTPException(404) si introuvable.
    """
    repo = get_results_repo()
    res = repo.get(analysis_id)
    if not res:
        raise HTTPException(status_code=404, detail="Résultat introuvable")
    return res


@router.post("/explain", response_model=AnalysisResult)
def refine_explanations(payload: AnalysisResult) -> AnalysisResult:
    """
    But / Utilité :
        Regénère/raffine uniquement les explications pour un résultat donné.

    Conditions d'utilisation (préconditions) :
        Le résultat fourni doit être cohérent (matches/réco/pathway déjà présents).

    Entrées :
        payload (AnalysisResult): résultat existant.

    Sorties :
        AnalysisResult : même résultat avec champ `explanations` mis à jour.

    Effets de bord :
        Aucune écriture par défaut (ne remplace pas dans le repo). À la charge de l'appelant si souhaité.

    Exceptions :
        Aucune spécifique ici.
    """
    expl = ExplanationService()
    payload.explanations = expl.build_from_matches(payload.matches, payload.recommended_careers)
    return payload

