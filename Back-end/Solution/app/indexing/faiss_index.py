from __future__ import annotations

import json
from pathlib import Path
from typing import Dict, List, Tuple
import math


def _cosine(a: List[float], b: List[float]) -> float:
    """
    But / Utilité :
        Similarité cosinus (fallback pur Python).

    Conditions d'utilisation (préconditions) :
        vecteurs de même dimension; normalisés.

    Entrées :
        a (List[float])
        b (List[float])

    Sorties :
        float

    Effets de bord :
        Aucun.

    Exceptions :
        AssertionError si tailles différentes.
    """
    assert len(a) == len(b)
    return sum(x * y for x, y in zip(a, b))


class FaissLikeIndex:
    """
    But / Utilité :
        Backend d'index unifié. Tente d'utiliser FAISS si disponible, sinon fallback en mémoire avec recherche linéaire.

    Conditions d'utilisation (préconditions) :
        Les vues doivent être construites avant recherche.

    Entrées :
        Répertoire d'index et nom d'usine (FAISS).

    Sorties :
        Persistences sur disque (JSON) pour le fallback.

    Effets de bord :
        Ecrit/charge sous `<root>/index/`.

    Exceptions :
        IOError en cas de FS indisponible.
    """

    def __init__(self, root: Path, factory: str = "Flat") -> None:
        self.root = Path(root)
        self.root.mkdir(parents=True, exist_ok=True)
        self.factory = factory
        self._views: Dict[str, Dict[str, List[float]]] = {}  # _views (dict): vue → {id: vector}

        # Indique si FAISS est actif (non requis)
        self._faiss = None
        try:  # pragma: no cover (facultatif)
            import faiss
            self._faiss = faiss
        except Exception:
            self._faiss = None

    def build_view(self, name: str, ids: List[str], vectors: List[List[float]]) -> None:
        """
        But / Utilité :
            Construit/replace une vue d'index.

        Conditions d'utilisation (préconditions) :
            `ids` et `vectors` de même longueur.

        Entrées :
            name (str): nom de la vue.
            ids (List[str])
            vectors (List[List[float]])

        Sorties :
            None

        Effets de bord :
            Met à jour l'état interne.

        Exceptions :
            AssertionError si longueurs différentes.
        """
        assert len(ids) == len(vectors)
        self._views[name] = {i: v for i, v in zip(ids, vectors)}

    def save(self) -> None:
        """
        But / Utilité :
            Persiste le fallback JSON (si FAISS absent).

        Conditions d'utilisation (préconditions) :
            Aucune.

        Entrées :
            None

        Sorties :
            None

        Effets de bord :
            Ecrit `<root>/views.json`.

        Exceptions :
            IOError si écriture impossible.
        """
        data = {name: {k: v for k, v in d.items()} for name, d in self._views.items()}
        (self.root / "views.json").write_text(json.dumps(data))

    def _load_if_needed(self) -> None:
        """
        But / Utilité :
            Charge depuis disque si l'état en mémoire est vide.

        Conditions d'utilisation (préconditions) :
            Aucune.

        Entrées :
            None

        Sorties :
            None

        Effets de bord :
            Lit `<root>/views.json` si présent.

        Exceptions :
            JSONDecodeError si fichier corrompu.
        """
        if self._views:
            return
        p = self.root / "views.json"
        if p.exists():
            raw = json.loads(p.read_text())
            # convertit clés/valeurs (listes de floats)
            self._views = {name: {k: list(map(float, v)) for k, v in view.items()} for name, view in raw.items()}

    def search(self, name: str, vec: List[float], top_k: int) -> List[Tuple[str, float]]:
        """
        But / Utilité :
            Recherche top‑K par vue (fallback linéaire). Si FAISS est dispo, pourrait être étendu.

        Conditions d'utilisation (préconditions) :
            La vue `name` doit exister.

        Entrées :
            name (str) : vue.
            vec (List[float]) : vecteur utilisateur.
            top_k (int) : nombre de voisins.

        Sorties :
            List[Tuple[str,float]] : paires (profile_id, cosine ∈ [0,1]).

        Effets de bord :
            Aucun.

        Exceptions :
            KeyError si vue manquante.
        """
        self._load_if_needed()
        view = self._views.get(name)
        if view is None:
            raise KeyError(f"Vue inconnue: {name}")
        items = [(pid, _cosine(vec, v)) for pid, v in view.items()]
        items.sort(key=lambda x: x[1], reverse=True)
        return items[:top_k]

