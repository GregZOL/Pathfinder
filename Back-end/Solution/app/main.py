from fastapi import FastAPI
from .config import Settings, get_settings
from .routers import analysis, profiles


def create_app() -> FastAPI:
    """
    But / Utilité :
        Crée et configure l'application FastAPI, puis monte les routeurs.

    Conditions d'utilisation (préconditions) :
        Aucune. Charge les réglages via get_settings().

    Entrées :
        None

    Sorties :
        FastAPI : instance d'application configurée.

    Effets de bord :
        Aucune écriture. Lit les variables d'environnement via Settings.

    Exceptions :
        Aucune exception spécifique n'est levée ici.
    """
    settings: Settings = get_settings()  # settings (Settings): configuration globale; utilisé par routes/health
    app = FastAPI(title="Pathfinder Analyse IA", version="0.1.0")

    # Montages de routeurs
    app.include_router(analysis.router, prefix="/analysis", tags=["analysis"])
    app.include_router(profiles.router, prefix="/profiles", tags=["profiles"])

    @app.get("/health")
    def health():
        """
        But / Utilité :
            Endpoint de santé; expose versions et backend embeddings.

        Conditions d'utilisation (préconditions) :
            Aucune.

        Entrées :
            None

        Sorties :
            dict : informations de santé et config utile.

        Effets de bord :
            Aucun.

        Exceptions :
            Aucune.
        """
        return {
            "status": "ok",
            "app_version": "0.1.0",
            "env": settings.app_env,
            "embeddings_backend": settings.embeddings_backend,
            "data_dir": str(settings.data_dir),
        }

    return app


app = create_app()

