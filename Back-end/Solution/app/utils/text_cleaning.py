from __future__ import annotations

import re


def simple_clean(text: str) -> str:
    """
    But / Utilité :
        Nettoyage très léger (espaces, case) — utilitaire générique.

    Conditions d'utilisation (préconditions) :
        `text` string.

    Entrées :
        text (str)

    Sorties :
        str

    Effets de bord :
        Aucun.

    Exceptions :
        Aucune.
    """
    t = (text or "").strip().lower()
    t = re.sub(r"\s+", " ", t)
    return t

