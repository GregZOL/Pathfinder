from __future__ import annotations

from typing import Dict, List
from ..schemas.analysis_outputs import Match, RecommendedCareer


class ExplanationService:
    """
    But / Utilité :
        Construit un ensemble d'explications lisibles pour l'utilisateur à partir des matches et recos.

    Conditions d'utilisation (préconditions) :
        Entrées cohérentes (scores calculés auparavant).

    Entrées :
        Méthodes consomment listes de Match et RecommendedCareer.

    Sorties :
        Dictionnaire de listes de raisons par catégorie.

    Effets de bord :
        Aucun.

    Exceptions :
        Aucune.
    """

    def build_from_matches(self, matches: List[Match], recos: List[RecommendedCareer]) -> Dict[str, List[str]]:
        """
        But / Utilité :
            Construit des raisons expliquant les matches et les recommandations.

        Conditions d'utilisation (préconditions) :
            `matches` et `recos` non vides idéalement.

        Entrées :
            matches (List[Match]) : similarités top‑K.
            recos (List[RecommendedCareer]) : recommandations proposées.

        Sorties :
            Dict[str, List[str]] : clés comme 'similarities', 'recommendations'.

        Effets de bord :
            Aucun.

        Exceptions :
            Aucune.
        """
        reasons_sim = []
        if matches:
            best = matches[0]
            reasons_sim.append(
                f"Profil {best.profile_id} présente une similarité globale de {best.score:.2f}, avec des vues {', '.join(k for k in best.per_view.keys())}."
            )
            if best.features_contributives:
                kinds = {f.kind for f in best.features_contributives}
                reasons_sim.append(
                    f"Contributions clés: {', '.join(sorted(kinds))}."
                )

        reasons_reco = []
        for r in recos[:3]:
            reasons_reco.append(
                f"Recommandation {r.title} / {r.industry} (score {r.score:.2f}) — raisons: {', '.join(r.reasons)}"
            )

        return {"similarities": reasons_sim, "recommendations": reasons_reco}

