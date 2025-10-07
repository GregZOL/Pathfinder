from __future__ import annotations

from typing import List


def tokenize(text: str) -> List[str]:
    """
    But / Utilité :
        Tokenisation simplifiée (split espace).

    Conditions d'utilisation (préconditions) :
        `text` string.

    Entrées :
        text (str)

    Sorties :
        List[str]

    Effets de bord :
        Aucun.

    Exceptions :
        Aucune.
    """
    return (text or "").split()

