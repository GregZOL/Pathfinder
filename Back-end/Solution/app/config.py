from __future__ import annotations

from pathlib import Path
from functools import lru_cache
from pydantic import BaseModel
from pydantic_settings import BaseSettings, SettingsConfigDict
from dotenv import load_dotenv


class Settings(BaseSettings):
    """
    But / Utilité :
        Centralise la configuration de l'application (chemins, backend embeddings, etc.).

    Conditions d'utilisation (préconditions) :
        .env optionnel à la racine `Solution/.env` ou dans le CWD.

    Entrées :
        Variables d'environnement (.env / OS): APP_ENV, DATA_DIR, EMBEDDINGS_BACKEND, SENTENCE_MODEL, INDEX_FACTORY.

    Sorties :
        Settings : instance immuable utilisée dans toute l'app.

    Effets de bord :
        Lecture du fichier .env si présent.

    Exceptions :
        Aucune spécifique (Pydantic gère les validations de types de base).
    """

    model_config = SettingsConfigDict(env_file=None, case_sensitive=False)

    app_env: str = "dev"  # app_env (str): environnement d'exécution; utilisé par /health
    data_dir: Path = Path("Solution/data")  # data_dir (Path): répertoire data; utilisé par repos et index

    embeddings_backend: str = "stub"  # embeddings_backend (str): "stub" ou "sentence_transformers"
    sentence_model: str = "sentence-transformers/all-MiniLM-L6-v2"  # sentence_model (str): modèle ST si utilisé
    index_factory: str = "Flat"  # index_factory (str): type d'index FAISS si dispo


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    """
    But / Utilité :
        Charge et met en cache les réglages.

    Conditions d'utilisation (préconditions) :
        Peut charger .env placé en `Solution/.env`.

    Entrées :
        None

    Sorties :
        Settings : configuration globale.

    Effets de bord :
        Charge .env si présent.

    Exceptions :
        Aucune.
    """
    # Charge .env local s'il existe
    for candidate in (Path("Solution/.env"), Path(".env")):
        if candidate.exists():
            load_dotenv(candidate)
            break
    return Settings()

