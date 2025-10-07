# Pathfinder — Backend « Analyse IA » (Solution)

Ce dossier contient une implémentation autonome du back‑end d'analyse IA pour Pathfinder.

Objectifs principaux:
- Ingestion de profils LinkedIn pseudonymisés (JSON/CSV).
- Prétraitement + embeddings (backend local ou stub déterministe).
- Index vectoriel (FAISS si dispo, sinon fallback pur Python).
- Similarités pondérées multi‑vues (texte, compétences, industries).
- Recommandations métiers/industries, explications, et parcours individualisé.
- API FastAPI et tests pytest.

Important:
- Aucun changement côté Front‑end; tout le nouveau code vit ici.
- Par défaut, l'implémentation fonctionne sans dépendances lourdes (mode stub) pour faciliter l'exécution offline. Vous pouvez activer des modèles réels via les variables d'environnement.

## Installation rapide

1) Créez un environnement Python 3.10+ puis installez les dépendances:

```
python -m venv .venv
. .venv/bin/activate
pip install -r Solution/requirements.txt
```

2) Configurez l'environnement:

```
cp Solution/.env.example Solution/.env
```

3) Lancer l'API en local:

```
make -C Solution dev
```

API: http://127.0.0.1:8000

## Variables d'environnement (.env)

- `APP_ENV`: env (dev|prod)
- `DATA_DIR`: chemin data persistant (défaut: `Solution/data`)
- `EMBEDDINGS_BACKEND`: `stub` (défaut) ou `sentence_transformers`
- `SENTENCE_MODEL`: nom du modèle (si backend ST), ex: `sentence-transformers/all-MiniLM-L6-v2`
- `INDEX_FACTORY`: type FAISS (si installé), ex: `Flat`

Le mode `stub` génère des vecteurs déterministes à partir du texte (hash) — utile pour les tests et environnements offline.

## Endpoints principaux

- `POST /analysis/run` — lance une analyse pour un profil utilisateur.
- `GET  /analysis/{analysis_id}` — récupère un résultat.
- `POST /analysis/explain` — regénère/affine l'explication.
- `POST /profiles/ingest` — ingère un lot de profils (JSON/CSV minimal).
- `POST /profiles/reindex` — reconstruit/recharge l'index.
- `GET  /health` — statut et versions.

Voir `app/schemas/` pour les schémas d'entrée/sortie.

## Données

Par défaut, les données et index sont stockés sous `Solution/data/`:

- `profiles.jsonl` — profils ingérés (pseudonymisés);
- `index/` — index vectoriels (une vue par type: texte, skills, industries);
- `results/` — résultats d'analyses (JSON par ID).

## Commandes utilitaires

Dans le répertoire `Solution/`:

```
make dev       # lance l'API (uvicorn)
make test      # exécute pytest
make reindex   # reconstruit l'index à partir des profils présents
```

## Notes de performances

- Le mode `stub` est rapide et sans dépendances lourdes mais les scores ne sont pas sémantiques.
- Pour une qualité supérieure, installez `sentence-transformers` et (optionnel) `faiss-cpu` puis passez `EMBEDDINGS_BACKEND=sentence_transformers`.

## Limites et TODOs

- Les parcours individualisés sont générés à partir de règles heuristiques; à enrichir avec plus de contenus.
- L'indexation incrémentale est simplifiée; à étendre pour très grands jeux de données.
- Ajouter un stockage SQLAlchemy optionnel si besoin (actuellement FS JSONL).

