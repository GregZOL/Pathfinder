from __future__ import annotations

from typing import List
from ..schemas.analysis_inputs import UserProfileIn
from ..schemas.analysis_outputs import Pathway, PathwayStep, Match, RecommendedCareer


class PathwayService:
    """
    But / Utilité :
        Génére un parcours individualisé heuristique à partir des gaps de compétences et des recos.

    Conditions d'utilisation (préconditions) :
        Données utilisateur et matches disponibles.

    Entrées :
        Utilise les compétences manquantes détectées dans les matches et les industries recommandées.

    Sorties :
        Pathway avec quelques étapes concrètes.

    Effets de bord :
        Aucun.

    Exceptions :
        Aucune.
    """

    def build(self, user: UserProfileIn, matches: List[Match], recos: List[RecommendedCareer]) -> Pathway:
        """
        But / Utilité :
            Construit un parcours avec 3–4 étapes: apprentissage skill clé, mini‑projet, réseau/mentorat, revue.

        Conditions d'utilisation (préconditions) :
            Listes possiblement vides — renvoie un parcours minimal.

        Entrées :
            user (UserProfileIn) : utilisateur.
            matches (List[Match]) : correspondances.
            recos (List[RecommendedCareer]) : recommandations.

        Sorties :
            Pathway : étapes ordonnées.

        Effets de bord :
            Aucun.

        Exceptions :
            Aucune.
        """
        # Collecte 3 compétences manquantes les plus fréquentes dans les 5 meilleurs matches
        missing_counts = {}  # missing_counts (dict): fréquence des skills manquantes; utilisé localement
        for m in matches[:5]:
            for f in m.features_contributives:
                if f.kind == "missing_skill":
                    missing_counts[f.value] = missing_counts.get(f.value, 0) + 1
        top_missing = [k for k, _ in sorted(missing_counts.items(), key=lambda x: x[1], reverse=True)[:3]]

        steps: List[PathwayStep] = []
        if top_missing:
            steps.append(
                PathwayStep(
                    description=f"Acquérir la compétence clé: {top_missing[0]}",
                    timeframe="2–4 semaines",
                    resources=["https://www.coursera.org", "https://openclassrooms.com"],
                )
            )
        steps.append(
            PathwayStep(
                description="Réaliser un mini-projet et publier un livrable (GitHub/Portfolio)",
                timeframe="2–3 semaines",
                resources=["https://github.com/new", "https://www.notion.so"],
            )
        )
        if recos:
            steps.append(
                PathwayStep(
                    description=f"Prendre contact avec 3 professionnels ({recos[0].industry}) et demander un retour",
                    timeframe="1–2 semaines",
                    resources=["https://www.linkedin.com"],
                )
            )
        steps.append(
            PathwayStep(
                description="Revue de progression et plan d'étape suivant",
                timeframe="1 semaine",
                resources=[],
            )
        )

        return Pathway(steps=steps)

