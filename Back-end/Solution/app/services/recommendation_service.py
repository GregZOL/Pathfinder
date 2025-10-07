from __future__ import annotations

from typing import Dict, List
from ..schemas.analysis_outputs import RecommendedCareer, Match


class RecommendationService:
    """
    But / Utilité :
        Génère des recommandations de métiers/industries à partir des meilleurs matches.

    Conditions d'utilisation (préconditions) :
        Disposer d'informations basiques (industries, titres d'expériences) pour les profils de référence.

    Entrées :
        Méthodes consomment la liste de Match et un mapping profile_id → profil.

    Sorties :
        Liste de RecommendedCareer ordonnée par score.

    Effets de bord :
        Aucun.

    Exceptions :
        Aucune.
    """

    def from_matches(self, matches: List[Match], profiles_by_id: Dict[str, Dict]) -> List[RecommendedCareer]:
        """
        But / Utilité :
            Déduit des métiers/industries probables depuis les similarités.

        Conditions d'utilisation (préconditions) :
            `profiles_by_id` doit couvrir les profile_id des matches.

        Entrées :
            matches (List[Match]) : top‑K.
            profiles_by_id (Dict[str, Dict]) : profils de référence.

        Sorties :
            List[RecommendedCareer] : triée par score.

        Effets de bord :
            Aucun.

        Exceptions :
            Aucune.
        """
        # Agrège des votes par industrie et titre courant du match le plus fort
        industry_score: Dict[str, float] = {}
        title_score: Dict[str, float] = {}
        for m in matches[:10]:  # se concentre sur top‑10
            p = profiles_by_id.get(m.profile_id, {})
            for ind in (p.get("industries") or []):
                industry_score[ind] = industry_score.get(ind, 0.0) + m.score
            # titre premier si dispo
            exp = (p.get("experiences") or [{}])[0] if p else {}
            title = exp.get("title") if isinstance(exp, dict) else None
            if title:
                title_score[title] = title_score.get(title, 0.0) + m.score

        # Compose quelques recos en mixant top industries + titres
        top_inds = sorted(industry_score.items(), key=lambda x: x[1], reverse=True)[:5]
        top_titles = sorted(title_score.items(), key=lambda x: x[1], reverse=True)[:5]

        recos: List[RecommendedCareer] = []
        for i, (ind, iscore) in enumerate(top_inds):
            # associé à un titre plausible s'il existe
            title = top_titles[i][0] if i < len(top_titles) else (top_titles[0][0] if top_titles else "Profil lié")
            reasons = [f"Industrie fréquente dans vos correspondances: {ind}"]
            recos.append(RecommendedCareer(title=title or "Rôle lié", industry=ind, score=min(1.0, iscore), reasons=reasons))

        return recos

