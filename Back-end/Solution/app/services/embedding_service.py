from __future__ import annotations

import hashlib
import math
from typing import List
from ..config import get_settings, Settings


class EmbeddingService:
    """
    But / Utilité :
        Produit des embeddings pour textes. Deux backends possibles: `stub` (déterministe, offline) ou `sentence_transformers`.

    Conditions d'utilisation (préconditions) :
        En mode `sentence_transformers`, la lib et le modèle doivent être installés et accessibles.

    Entrées :
        Méthodes: liste de textes.

    Sorties :
        Liste de vecteurs (List[List[float]]), normalisés pour cosinus.

    Effets de bord :
        Aucun, sauf chargement de modèle si backend ST.

    Exceptions :
        ImportError si backend ST demandé mais indisponible.
    """

    def __init__(self) -> None:
        settings: Settings = get_settings()
        self.backend: str = settings.embeddings_backend  # backend (str): stub ou sentence_transformers; utilisé localement
        self._st_model = None
        if self.backend == "sentence_transformers":
            try:
                from sentence_transformers import SentenceTransformer  # type: ignore
            except Exception as e:  # pragma: no cover (import optionnel)
                raise ImportError("sentence-transformers non disponible") from e
            self._st_model = SentenceTransformer(settings.sentence_model)

    def _hash_embed(self, text: str, dim: int = 256) -> List[float]:
        """
        But / Utilité :
            Backend stub: génère un vecteur déterministe à partir d'un hash du texte.

        Conditions d'utilisation (préconditions) :
            `text` string quelconque.

        Entrées :
            text (str) : texte à encoder.
            dim (int)  : dimension du vecteur (défaut 256).

        Sorties :
            List[float] : vecteur unitaire pour cosine.

        Effets de bord :
            Aucun.

        Exceptions :
            Aucune.
        """
        h = hashlib.sha256(text.encode("utf-8")).digest()
        vals = [b / 255.0 for b in h] * (dim // len(h) + 1)
        v = vals[:dim]
        # Normalisation L2
        n = math.sqrt(sum(x * x for x in v)) or 1.0
        return [x / n for x in v]

    def encode(self, texts: List[str]) -> List[List[float]]:
        """
        But / Utilité :
            Encode une liste de textes en vecteurs normalisés.

        Conditions d'utilisation (préconditions) :
            `texts` non vide idéalement (mais supporte vide).

        Entrées :
            texts (List[str]) : textes à encoder.

        Sorties :
            List[List[float]] : embeddings unitarisés.

        Effets de bord :
            Peut charger un modèle (backend ST) au premier appel.

        Exceptions :
            ImportError si backend ST demandé mais indisponible.
        """
        if self.backend == "sentence_transformers":  # pragma: no cover
            assert self._st_model is not None
            vecs = self._st_model.encode(texts, normalize_embeddings=True)
            return [list(map(float, v)) for v in vecs]
        # stub
        return [self._hash_embed(t or "") for t in texts]

