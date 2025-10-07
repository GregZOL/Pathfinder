from __future__ import annotations

from typing import Dict, List, Tuple
import math


def _cosine(a: List[float], b: List[float]) -> float:
    """
    But / Utilité :
        Calcule la similarité cosinus entre deux vecteurs unitaires.

    Conditions d'utilisation (préconditions) :
        `a` et `b` de même dimension et déjà normalisés.

    Entrées :
        a (List[float]) : vecteur 1.
        b (List[float]) : vecteur 2.

    Sorties :
        float : similarité cosinus ∈ [-1,1].

    Effets de bord :
        Aucun.

    Exceptions :
        AssertionError si dimensions différentes.
    """
    assert len(a) == len(b)
    return sum(x * y for x, y in zip(a, b))


class SimilarityService:
    """
    But / Utilité :
        Agrège des similarités par vue en un score global pondéré.

    Conditions d'utilisation (préconditions) :
        Les scores par vue doivent être normalisés ∈ [0,1].

    Entrées :
        Voir `combine`.

    Sorties :
        Scores agrégés.

    Effets de bord :
        Aucun.

    Exceptions :
        Aucune spécifique.
    """

    def normalize_weights(self, weights: Dict[str, float]) -> Dict[str, float]:
        """
        But / Utilité :
            Normalise des poids pour que la somme ≈ 1.0.

        Conditions d'utilisation (préconditions) :
            Dictionnaire non vide.

        Entrées :
            weights (Dict[str,float]) : poids bruts.

        Sorties :
            Dict[str,float] : poids normalisés.

        Effets de bord :
            Aucun.

        Exceptions :
            Aucune.
        """
        s = sum(max(0.0, float(v)) for v in weights.values()) or 1.0  # s (float): somme positive; utilisé localement
        return {k: max(0.0, float(v)) / s for k, v in weights.items()}

    def combine(self, per_view: Dict[str, float], weights: Dict[str, float]) -> float:
        """
        But / Utilité :
            Combine des scores par vue en score global via somme pondérée.

        Conditions d'utilisation (préconditions) :
            `per_view` et `weights` partagent les mêmes clés (vues) pertinentes.

        Entrées :
            per_view (Dict[str,float]) : scores par vue ∈ [0,1].
            weights (Dict[str,float])  : poids (normalisés en interne).

        Sorties :
            float : score global ∈ [0,1] (avec clamp).

        Effets de bord :
            Aucun.

        Exceptions :
            Aucune.
        """
        w = self.normalize_weights(weights)
        s = sum(per_view.get(k, 0.0) * w.get(k, 0.0) for k in w)
        return max(0.0, min(1.0, s))

