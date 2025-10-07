from __future__ import annotations


class AppError(Exception):
    """
    But / Utilité :
        Exception de base pour les erreurs applicatives.

    Conditions d'utilisation (préconditions) :
        None.

    Entrées :
        message (str)

    Sorties :
        None

    Effets de bord :
        Aucun.

    Exceptions :
        Hérite d'Exception.
    """

    def __init__(self, message: str) -> None:
        super().__init__(message)

