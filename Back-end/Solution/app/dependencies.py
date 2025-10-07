from __future__ import annotations

from functools import lru_cache
from .config import get_settings, Settings
from .repositories.profiles_repo import ProfilesRepository
from .repositories.results_repo import ResultsRepository
from .services.indexing_service import IndexingService
from .indexing.faiss_index import FaissLikeIndex


@lru_cache(maxsize=1)
def get_profiles_repo() -> ProfilesRepository:
    """
    But / Utilité :
        Fournit un singleton de dépôt de profils (FS JSONL).

    Conditions d'utilisation (préconditions) :
        Le répertoire DATA_DIR doit être accessible en écriture.

    Entrées :
        None

    Sorties :
        ProfilesRepository : instance unique.

    Effets de bord :
        Crée les dossiers si manquants.

    Exceptions :
        IOError en cas de FS non accessible.
    """
    settings: Settings = get_settings()
    return ProfilesRepository(settings.data_dir)


@lru_cache(maxsize=1)
def get_results_repo() -> ResultsRepository:
    """
    But / Utilité :
        Fournit le dépôt de résultats d'analyse (FS JSON).

    Conditions d'utilisation (préconditions) :
        Accès écriture au DATA_DIR.

    Entrées :
        None

    Sorties :
        ResultsRepository : instance.

    Effets de bord :
        Crée les dossiers si manquants.

    Exceptions :
        IOError en cas de FS non accessible.
    """
    settings: Settings = get_settings()
    return ResultsRepository(settings.data_dir)


@lru_cache(maxsize=1)
def get_indexing_service() -> IndexingService:
    """
    But / Utilité :
        Expose un service d'indexation unique qui gère plusieurs vues.

    Conditions d'utilisation (préconditions) :
        None.

    Entrées :
        None

    Sorties :
        IndexingService : service initialisé avec le backend d'index.

    Effets de bord :
        Crée des répertoires d'index si besoin.

    Exceptions :
        IOError si FS non accessible.
    """
    settings: Settings = get_settings()
    backend = FaissLikeIndex(settings.data_dir / "index", settings.index_factory)
    return IndexingService(backend)

