from __future__ import annotations

import re
from typing import List, Dict


class PreprocessingService:
    """
    But / Utilité :
        Fournit des utilitaires de nettoyage/normalisation de texte et d'agrégation de champs profils.

    Conditions d'utilisation (préconditions) :
        Entrées strings ou listes de strings; encodage UTF‑8.

    Entrées :
        Méthodes pures; voir signatures.

    Sorties :
        Chaînes nettoyées/agrégées pour embeddings et index.

    Effets de bord :
        Aucun.

    Exceptions :
        Aucune spécifique.
    """

    _clean_re = re.compile(r"\s+")  # _clean_re (Pattern): compactage des espaces; utilisé par clean_text()

    def clean_text(self, text: str) -> str:
        """
        But / Utilité :
            Nettoie une chaîne: lower, supprime espaces excédentaires.

        Conditions d'utilisation (préconditions) :
            `text` non nul; string.

        Entrées :
            text (str) : texte source.

        Sorties :
            str : texte nettoyé.

        Effets de bord :
            Aucun.

        Exceptions :
            Aucune.
        """
        t = (text or "").strip().lower()
        t = self._clean_re.sub(" ", t)
        return t

    def aggregate_profile_text(self, item: Dict) -> str:
        """
        But / Utilité :
            Agrège les champs textuels d'un profil (headline, summary, experiences) en un seul bloc.

        Conditions d'utilisation (préconditions) :
            `item` type dict compatible avec LinkedInProfileIn.

        Entrées :
            item (Dict) : profil.

        Sorties :
            str : texte agrégé nettoyé.

        Effets de bord :
            Aucun.

        Exceptions :
            Aucune.
        """
        parts: List[str] = []  # parts (List[str]): morceaux textuels; utilisé localement
        for k in ("headline", "summary"):
            if item.get(k):
                parts.append(str(item.get(k)))
        for exp in item.get("experiences", []) or []:
            title = exp.get("title") if isinstance(exp, dict) else getattr(exp, "title", None)
            desc = exp.get("description") if isinstance(exp, dict) else getattr(exp, "description", None)
            if title:
                parts.append(title)
            if desc:
                parts.append(desc)
        text = ". ".join(parts)
        return self.clean_text(text)

    def list_to_text(self, items: List[str]) -> str:
        """
        But / Utilité :
            Transforme une liste de libellés (skills, industries) en bloc texte pour embeddings.

        Conditions d'utilisation (préconditions) :
            items liste de strings.

        Entrées :
            items (List[str]) : valeurs libres.

        Sorties :
            str : chaîne nettoyée (items joints par ", ").

        Effets de bord :
            Aucun.

        Exceptions :
            Aucune.
        """
        return self.clean_text(
            ", ".join([i for i in (items or []) if i is not None])
        )

