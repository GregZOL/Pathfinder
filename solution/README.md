Pathfinder — Backend simplifié

Overview
- Backend FastAPI minimaliste sous `solution/backend` (auth, évaluation, catalogue, recos, plans).
- Architecture allégée: une seule API (pas de microservice séparé).

Quickstart
- Créer un virtualenv et installer les dépendances:
  - `python -m venv .venv && source .venv/bin/activate`
  - `make setup` (ou `pip install -r solution/backend/requirements.txt`)
- Lancer le serveur:
  - `export BETA_CODE=PF-BETA-2025`
  - `make dev` (ou `cd solution/backend && uvicorn app.main:app --reload`)
- Ouvrir la doc: http://127.0.0.1:8000/docs

Environnement
- `SECRET_KEY` (defaut: `DEV_ONLY_CHANGE_ME`)
- `BETA_CODE` (defaut: `PF-BETA-2025`)
- `MYSQL_DSN` (optionnel; si défini, MySQL via SQLAlchemy)
- `JWT_EXP_HOURS` (defaut: `12`)

Base de données
- SQLite par défaut: `solution/backend/pathfinder.db`.
- Tables créées automatiquement au démarrage.
- Si le catalogue est vide, les données partagées sont importées automatiquement.

Endpoints (MVP)
- Auth: `POST /auth/register`, `POST /auth/login`, `GET /auth/me`
- Assessments: `GET /assessments/mbti`, `POST /assessments/mbti/score`
- Catalog: `GET /catalog/occupations`, `GET /catalog/occupations/{id}`
- Recommendation: `POST /recommendation/suggest`
- Plans (paywall fictif): `POST /plans/preview`, `POST /plans/unlock`, `GET /plans/{id}`
- Admin: `POST /admin/seed/catalog` (ADMIN requis si un admin existe déjà)

Tests & outils
- `make test` pour lancer les tests.
- `make fe` pour servir le front statique sur http://127.0.0.1:8080

Notes
- Les champs JSON sont stockés en TEXT dans SQLite et (dé)sérialisés en code.
- Le “paywall” est simulé via `BETA_CODE`.
