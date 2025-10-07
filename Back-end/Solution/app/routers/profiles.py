from __future__ import annotations

from typing import List
from fastapi import APIRouter, HTTPException
from ..schemas.profiles import LinkedInProfileIn
from ..dependencies import get_profiles_repo, get_indexing_service


router = APIRouter()


@router.post("/ingest")
def ingest_profiles(items: List[LinkedInProfileIn]) -> dict:
    """
    But / Utilité :
        Ingère un lot de profils LinkedIn pseudonymisés (JSON) dans le dépôt et met à jour l'index si nécessaire.

    Conditions d'utilisation (préconditions) :
        `items` doit contenir au moins un profil avec `profile_id` unique.

    Entrées :
        items (List[LinkedInProfileIn]) : profils à enregistrer.

    Sorties :
        dict : statistiques d'ingestion (insérés, mis à jour).

    Effets de bord :
        Ecrit `profiles.jsonl` sous DATA_DIR; pas de (re)index automatique.

    Exceptions :
        HTTPException(400) si liste vide.
    """
    if not items:
        raise HTTPException(status_code=400, detail="Aucun profil fourni")
    repo = get_profiles_repo()
    stats = repo.ingest(items)
    return {"status": "ok", **stats}


@router.post("/reindex")
def reindex() -> dict:
    """
    But / Utilité :
        Reconstruit tous les index de similarité à partir des profils en base.

    Conditions d'utilisation (préconditions) :
        Au moins un profil doit exister.

    Entrées :
        None

    Sorties :
        dict : info succincte (nb vecteurs/vues).

    Effets de bord :
        Ecrit les fichiers d'index sous DATA_DIR/index.

    Exceptions :
        HTTPException(404) si pas de profils disponibles.
    """
    repo = get_profiles_repo()
    svc = get_indexing_service()
    profiles = repo.load_all()
    if not profiles:
        raise HTTPException(status_code=404, detail="Aucun profil à indexer")
    info = svc.rebuild_all(profiles)
    return {"status": "ok", **info}

