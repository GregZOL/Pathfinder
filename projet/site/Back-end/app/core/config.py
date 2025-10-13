"""Config centrale (très simple) à base de variables d'env.

On ne complique pas: quelques champs utiles (environnement, secrets,
durée du token), et un DSN MySQL optionnel. Si rien n'est donné, on
reste sur SQLite local pour un setup sans friction.
"""
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    # Pydantic v2: configuration via SettingsConfigDict
    model_config = SettingsConfigDict(env_file=None, case_sensitive=False)
    # Nom d'environnement (affiché dans /health)
    env_name: str = "dev"

    # Sécurité / JWT (clés très basiques par défaut pour le dev)
    secret_key: str = "DEV_ONLY_CHANGE_ME"
    jwt_exp_hours: int = 12

    # Un "code bêta" tout simple pour déverrouiller un plan
    beta_code: str = "PF-BETA-2025"

    # Base de données (si vous mettez un DSN MySQL, on l'utilise)
    mysql_dsn: str | None = None

    # Intégrations externes
    openai_api_key: str | None = None  # à définir via OPENAI_API_KEY pour les appels GPT

    # Plus besoin de classe Config ni du mapping 'fields' en v2 :
    # pydantic-settings mappe automatiquement env_name -> ENV_NAME, etc.


settings = Settings()  # instanciation directe, pas de magie
