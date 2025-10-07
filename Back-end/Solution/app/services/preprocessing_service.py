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
            # Support dict or Pydantic model
            get = exp.get if isinstance(exp, dict) else lambda k, default=None: getattr(exp, k, default)
            title = get("title")
            company = get("company")
            desc = get("description")
            snippet = ""
            if title and company:
                snippet = f"{title} @ {company}"
            elif title:
                snippet = str(title)
            if snippet:
                parts.append(snippet)
            if desc:
                parts.append(str(desc))

        # Ajoute un condensé d'éducation
        for edu in item.get("education", []) or []:
            gete = edu.get if isinstance(edu, dict) else lambda k, default=None: getattr(edu, k, default)
            degree = gete("degree")
            school = gete("school")
            if degree and school:
                parts.append(f"{degree} @ {school}")
        text = ". ".join(parts)
        return self.clean_text(text)

    def aggregate_education_text(self, item: Dict) -> str:
        """
        But / Utilité :
            Concatène les entrées d'éducation sous forme "degree @ school".

        Conditions d'utilisation (préconditions) :
            item possède potentiellement une clé 'education'.

        Entrées :
            item (Dict)

        Sorties :
            str

        Effets de bord :
            Aucun.

        Exceptions :
            Aucune.
        """
        lines: List[str] = []
        for edu in item.get("education", []) or []:
            get = edu.get if isinstance(edu, dict) else lambda k, default=None: getattr(edu, k, default)
            degree = get("degree")
            school = get("school")
            if degree or school:
                if degree and school:
                    lines.append(f"{degree} @ {school}")
                else:
                    lines.append(str(degree or school))
        return self.clean_text("; ".join(lines))

    def aggregate_experience_text(self, item: Dict) -> str:
        """
        But / Utilité :
            Concatène les expériences sous forme "title @ company" + lieux.

        Conditions d'utilisation (préconditions) :
            item possède potentiellement une clé 'experiences'.

        Entrées :
            item (Dict)

        Sorties :
            str

        Effets de bord :
            Aucun.

        Exceptions :
            Aucune.
        """
        lines: List[str] = []
        for exp in item.get("experiences", []) or []:
            get = exp.get if isinstance(exp, dict) else lambda k, default=None: getattr(exp, k, default)
            title = get("title")
            company = get("company")
            city = get("city")
            country = get("country")
            chunk = ""
            if title and company:
                chunk = f"{title} @ {company}"
            elif title:
                chunk = str(title)
            if city or country:
                loc = ", ".join([v for v in [city, country] if v])
                chunk = f"{chunk} — {loc}" if chunk else loc
            if chunk:
                lines.append(chunk)
        return self.clean_text("; ".join(lines))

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
