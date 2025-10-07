from __future__ import annotations

from typing import Dict, List, Tuple
from ..indexing.faiss_index import FaissLikeIndex
from ..services.embedding_service import EmbeddingService
from ..services.preprocessing_service import PreprocessingService


class IndexingService:
    """
    But / Utilité :
        Construit et interroge des index par vue (texte, skills, industries) en s'appuyant sur un backend FAISS‑like.

    Conditions d'utilisation (préconditions) :
        Les profils doivent être fournis lors de la (re)construction.

    Entrées :
        Backend d'index et services d'embeddings/prétraitement.

    Sorties :
        Index persistants et résultats de recherche top‑K.

    Effets de bord :
        Ecrit des fichiers d'index dans DATA_DIR/index/.

    Exceptions :
        IOError si FS non accessible.
    """

    def __init__(self, backend: FaissLikeIndex) -> None:
        self.backend = backend
        self.emb = EmbeddingService()
        self.pre = PreprocessingService()

    def rebuild_all(self, profiles: List[Dict]) -> Dict[str, int]:
        """
        But / Utilité :
            Reconstruit l'ensemble des vues (profile_text, skills, industries).

        Conditions d'utilisation (préconditions) :
            `profiles` non vide.

        Entrées :
            profiles (List[Dict]) : profils de référence.

        Sorties :
            Dict[str,int] : nombre de vecteurs par vue.

        Effets de bord :
            Ecrit les index sur disque.

        Exceptions :
            IOError possible lors de l'écriture.
        """
        # Prépare les documents par vue
        p = self.pre
        texts = [p.aggregate_profile_text(pr) for pr in profiles]
        skills = [p.list_to_text(pr.get("skills", [])) for pr in profiles]
        industries = [p.list_to_text(pr.get("industries", [])) for pr in profiles]
        edu_texts = [p.aggregate_education_text(pr) for pr in profiles]
        exp_texts = [p.aggregate_experience_text(pr) for pr in profiles]

        # Embeddings
        e_texts = self.emb.encode(texts)
        e_skills = self.emb.encode(skills)
        e_inds = self.emb.encode(industries)
        e_edu = self.emb.encode(edu_texts)
        e_exp = self.emb.encode(exp_texts)

        # Ids (ordre aligné)
        ids = [pr["profile_id"] for pr in profiles]

        # Construction par vue
        self.backend.build_view("profile_text", ids, e_texts)
        self.backend.build_view("skills", ids, e_skills)
        self.backend.build_view("industries", ids, e_inds)
        # Vues additionnelles (non utilisées par défaut)
        self.backend.build_view("education_text", ids, e_edu)
        self.backend.build_view("experience_text", ids, e_exp)
        self.backend.save()
        return {"profile_text": len(ids), "skills": len(ids), "industries": len(ids), "education_text": len(ids), "experience_text": len(ids)}

    def search_multi(self, user_vecs: Dict[str, List[float]], top_k: int = 25) -> Dict[str, List[Tuple[str, float]]]:
        """
        But / Utilité :
            Interroge plusieurs vues et renvoie top‑K par vue.

        Conditions d'utilisation (préconditions) :
            Les vues demandées doivent exister (ou fallback linéaire interne du backend).

        Entrées :
            user_vecs (Dict[str,List[float]]) : vecteurs utilisateur par vue.
            top_k (int) : nombre de voisins à retourner.

        Sorties :
            Dict[str,List[Tuple[str,float]]] : (profile_id, score) par vue.

        Effets de bord :
            Aucun.

        Exceptions :
            Aucune.
        """
        res: Dict[str, List[Tuple[str, float]]] = {}
        for view, vec in user_vecs.items():
            res[view] = self.backend.search(view, vec, top_k)
        return res
