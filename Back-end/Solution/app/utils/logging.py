from __future__ import annotations

import logging


def get_logger(name: str) -> logging.Logger:
    """
    But / Utilité :
        Renvoie un logger standard configuré.

    Conditions d'utilisation (préconditions) :
        None.

    Entrées :
        name (str)

    Sorties :
        logging.Logger

    Effets de bord :
        Configure basiquement le logging si nécessaire.

    Exceptions :
        Aucune.
    """
    logger = logging.getLogger(name)
    if not logger.handlers:
        handler = logging.StreamHandler()
        fmt = logging.Formatter("%(asctime)s %(levelname)s %(name)s: %(message)s")
        handler.setFormatter(fmt)
        logger.addHandler(handler)
        logger.setLevel(logging.INFO)
    return logger

