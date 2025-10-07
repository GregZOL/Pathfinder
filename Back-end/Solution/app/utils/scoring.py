from __future__ import annotations

from typing import Dict


def clamp01(x: float) -> float:
    """
    But / Utilité :
        Clamp d'une valeur dans [0,1].

    Conditions d'utilisation (préconditions) :
        x float.

    Entrées :
        x (float)

    Sorties :
        float ∈ [0,1]

    Effets de bord :
        Aucun.

    Exceptions :
        Aucune.
    """
    return 0.0 if x < 0 else 1.0 if x > 1 else x


def normalize_weights(w: Dict[str, float]) -> Dict[str, float]:
    """
    But / Utilité :
        Normalise un dict de poids pour somme ≈ 1.

    Conditions d'utilisation (préconditions) :
        Dictionnaire non vide.

    Entrées :
        w (Dict[str,float])

    Sorties :
        Dict[str,float]

    Effets de bord :
        Aucun.

    Exceptions :
        Aucune.
    """
    s = sum(max(0.0, float(v)) for v in w.values()) or 1.0
    return {k: max(0.0, float(v)) / s for k, v in w.items()}

