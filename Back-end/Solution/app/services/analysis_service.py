from __future__ import annotations

from typing import Dict, List
from ..schemas.analysis_inputs import UserProfileIn, AnalysisOptions
from ..schemas.analysis_outputs import (
    AnalysisResult,
    Match,
    FeatureContribution,
    RecommendedCareer,
    Pathway,
    PathwayStep,
)
from .preprocessing_service import PreprocessingService
from .embedding_service import EmbeddingService
from .similarity_service import SimilarityService
from .recommendation_service import RecommendationService
from .explanation_service import ExplanationService
from .pathway_service import PathwayService
from ..services.indexing_service import IndexingService


class AnalysisService:
    """
    But / Utilité :
        Orchestrateur du pipeline d'analyse utilisateur → similarités → récos → explications → parcours.

    Conditions d'utilisation (préconditions) :
        Index initialisé (ou fallback linéaire) et profils ingérés.

    Entrées :
        Services de prétraitement/embeddings/similarité/reco/expl/chemin.

    Sorties :
        AnalysisResult complet.

    Effets de bord :
        Aucun (persistance gérée par le router via ResultsRepository).

    Exceptions :
        Aucune spécifique ici.
    """

    def __init__(
        self,
        pre: PreprocessingService,
        emb: EmbeddingService,
        sim: SimilarityService,
        reco: RecommendationService,
        expl: ExplanationService,
        path: PathwayService,
        index: IndexingService,
    ) -> None:
        self.pre = pre
        self.emb = emb
        self.sim = sim
        self.reco = reco
        self.expl = expl
        self.path = path
        self.index = index

    def run(self, analysis_id: str, user: UserProfileIn, options: AnalysisOptions | None, profiles: List[Dict]) -> AnalysisResult:
        """
        But / Utilité :
            Exécute l'analyse utilisateur bout‑en‑bout et renvoie un AnalysisResult.

        Conditions d'utilisation (préconditions) :
            `profiles` non vide; `analysis_id` unique.

        Entrées :
            analysis_id (str)         : identifiant résultat.
            user (UserProfileIn)      : profil utilisateur.
            options (AnalysisOptions) : options de scoring.
            profiles (List[Dict])     : profils référence.

        Sorties :
            AnalysisResult : résultat structuré.

        Effets de bord :
            Aucun (pas de persistance ici).

        Exceptions :
            Aucune.
        """
        opts = options or AnalysisOptions()

        # 1) Prétraitement des vues utilisateur
        # text_user (str): aggrégat texte; utilisé pour vue 'profile_text'
        text_user = self.pre.clean_text((user.free_text or ""))
        # skills_user (str): concat skills; utilisée pour vue 'skills'
        skills_user = self.pre.list_to_text(list(user.skills_self.keys()))
        # industries_user (str): concat intérêts (proxy); utilisée pour vue 'industries'
        industries_user = self.pre.list_to_text(user.interests)

        # 2) Embeddings utilisateur par vue
        user_views = {
            "profile_text": text_user,
            "skills": skills_user,
            "industries": industries_user,
        }
        user_vecs = {k: self.emb.encode([v])[0] for k, v in user_views.items()}

        # 3) Recherche des plus proches voisins via index (ou fallback)
        # per_view_scores (Dict[str, List[tuple[id, score]]]): topK par vue
        try:
            per_view_scores = self.index.search_multi(user_vecs, top_k=opts.top_k)
        except KeyError:
            # Index absent/non chargé: reconstruit à la volée puis relance la recherche
            self.index.rebuild_all(profiles)
            per_view_scores = self.index.search_multi(user_vecs, top_k=opts.top_k)

        # 4) Agrégation des scores par profil
        by_profile: Dict[str, Dict[str, float]] = {}
        for view, items in per_view_scores.items():
            for pid, score in items:
                by_profile.setdefault(pid, {})[view] = score

        combined_matches: List[Match] = []
        for pid, per_view in by_profile.items():
            score = self.sim.combine(per_view, opts.weights)
            combined_matches.append(Match(profile_id=pid, score=score, per_view=per_view))

        combined_matches.sort(key=lambda m: m.score, reverse=True)
        combined_matches = combined_matches[: opts.top_k]

        # 5) Features contributives simples (skills communes/manquantes)
        pid_to_profile = {p["profile_id"]: p for p in profiles}
        for m in combined_matches:
            p = pid_to_profile.get(m.profile_id, {})
            ref_skills = set((p.get("skills") or []))
            user_skills = set(user.skills_self.keys())
            common = sorted(ref_skills & user_skills)
            missing = sorted(ref_skills - user_skills)
            m.features_contributives.extend(
                [FeatureContribution(kind="common_skill", value=s, weight=0.6) for s in common[:5]]
            )
            m.features_contributives.extend(
                [FeatureContribution(kind="missing_skill", value=s, weight=0.4) for s in missing[:5]]
            )

        # 6) Recommandations métiers/industries
        recos: List[RecommendedCareer] = self.reco.from_matches(combined_matches, pid_to_profile)

        # 7) Explications
        explanations = self.expl.build_from_matches(combined_matches, recos)

        # 8) Parcours initial
        pathway = self.path.build(user, combined_matches, recos)

        return AnalysisResult(
            analysis_id=analysis_id,
            matches=combined_matches,
            recommended_careers=recos,
            pathway=pathway,
            explanations=explanations,
        )
