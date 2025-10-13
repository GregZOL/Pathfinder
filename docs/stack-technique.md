# Stack technique — Pathfinder

Ce document présente la stack technique du dépôt Pathfinder et explique, en détail, les rôles de chaque composant. L’objectif est de permettre à un·e développeur·euse de comprendre rapidement l’architecture, les dépendances clés et les flux principaux.

## Vue d’ensemble

- Une API FastAPI unique (MVP): auth, évaluation MBTI-like, catalogue, recommandations, plans: `solution/backend/app/main.py`.
- Un générateur de données factices (profils « type LinkedIn ») pour expérimenter: `Back-end/generateur/`.
- Un front-end statique (HTML/CSS/JS) pour un mini test local: `Front-end/`.
- Orchestration locale via `Makefile` (simplifié) à la racine.

## Back-end MVP (FastAPI + SQLAlchemy)

- Entrée de l’application: `solution/backend/app/main.py`
  - Routeurs montés: `users`, `assessments`, `catalog`, `recommendation`, `plans`, `admin`.
  - Démarrage: création des tables + seed automatique du catalogue.
- Configuration: `solution/backend/app/core/config.py`
  - Variables: `ENV/ENV_NAME`, `SECRET_KEY`, `JWT_EXP_HOURS`, `BETA_CODE`, `MYSQL_DSN` (optionnel).
- Sécurité/JWT: `solution/backend/app/core/security.py`
  - Hash de mots de passe via `passlib[bcrypt]`.
  - Tokens JWT signés avec `python-jose` (algorithme HS256), dépendance `get_current_user`.
- Base de données: `solution/backend/app/db/session.py`
  - Par défaut SQLite (`sqlite:///./pathfinder.db`), MySQL si `MYSQL_DSN` est défini.
  - ORM SQLAlchemy; `SessionLocal`, `Base`, dépendance `get_db`.
- Modèles ORM: `solution/backend/app/db/models.py`
  - `User`, `UserProfile`, `AssessmentResult`, `Occupation`, `PathwayTemplate`, `PersonalizedPlan`, `EventAudit`.
  - Champs JSON stockés en `TEXT` (helper `JSONText` pour sérialisation/désérialisation).
- Catalogue & données statiques: `solution/backend/app/catalog/`
  - Service de seed et recherche: `service.py` (charge `occupations.json`, `pathways.json`, `resources.json`).
  - Routes REST: `routes.py` (liste, recherche, détail d’un métier/occupation).
- Évaluation (MBTI-like): `solution/backend/app/assessments/`
  - `routes.py`: expose les questions (`mbti_v1.json`) et la correction; persiste un `AssessmentResult`, met à jour `UserProfile.last_mbti_code`.
  - `scoring.py`: logique de scoring.
- Recommandation (heuristique transparente): `solution/backend/app/recommendation/routes.py`
  - Combine traits MBTI, intérêts et forces avec les métadonnées des occupations (skills, softskills, tags) pour un score 0–100.
  - Journalise un événement via la télémétrie.
- Plans personnalisés (Jinja2): `solution/backend/app/plans/`
  - `generator.py`: rendu d’un plan Markdown à partir d’un template `plan.md.j2` et règles simples contextuelles.
  - `routes.py`: prévisualisation (`/plans/preview`) et déverrouillage (`/plans/unlock`, code bêta via `BETA_CODE`), persistance `PersonalizedPlan`.
- Administration: `solution/backend/app/admin/routes.py`
  - Seed du catalogue (JSON fourni ou données embarquées) et bootstrap d’un ADMIN si nécessaire.
- Télémétrie minimale: `solution/backend/app/telemetry/events.py`
  - Insère des événements (type, payload, user_id) en base (`events_audit`).

Dépendances clés (fichier `solution/backend/requirements.txt`):
- `fastapi`, `uvicorn`, `pydantic<3`, `SQLAlchemy`, `passlib[bcrypt]`, `python-jose`, `jinja2`, `python-multipart`, `pytest`, `httpx`.

## Générateur de données (profils factices)

- Emplacement: `Back-end/generateur/`
  - Script principal: `generator.py` — génère des CSV et un `profiles.jsonl` aligné sur `LinkedInProfileIn` (utilisable par le microservice IA).
  - Modules d’assemblage: `parts/` (education, experiences, skills, certifications, languages, projects, mbti), `utils/` (villes, tirage pondéré, bridges), `dictionaries.py`.
  - Sans dépendances externes (stdlib).

## Front-end statique (MBTI)

- Emplacement: `Front-end/`
  - `Index.html`, `Style.css`, `questions.js`, `test.html`.
  - Calcul des axes/du type MBTI côté client; pas d’appel obligatoire au back-end.

## Exécution locale et scripts

- `Makefile` (simplifié) à la racine:
  - `make setup` pour installer les dépendances backend
  - `make dev` pour lancer l’API en hot-reload
  - `make test` pour la suite de tests backend
  - `make fe` pour servir le front statique sur `:8080`

## Configuration et variables d’environnement

- MVP (`solution/backend/app/core/config.py`):
  - `ENV/ENV_NAME`, `SECRET_KEY`, `JWT_EXP_HOURS`, `BETA_CODE`, `MYSQL_DSN`.
  - Base par défaut: SQLite local `solution/backend/pathfinder.db`.
  

## Persistance des données

- MVP (SQLAlchemy):
  - SQLite (défaut) ou MySQL; tables pour utilisateurs, profil, résultats d’évaluations, catalogue (occupations, templates), plans, événements.
  

## Sécurité et conformité

- Authentification JWT (HS256) et hachage bcrypt (`passlib`).
- Clé `SECRET_KEY` par défaut en dev: à surcharger en production.
- Rôles minimaux (USER/ADMIN) et endpoints admin protégés.
- Télémétrie simple (events audit) sans données sensibles; à compléter pour la production (PII, rétention, RGPD).

## Tests et qualité

- Tests `pytest` + clients `httpx`.
  - Backend: `solution/backend/tests/`
- Ciblent principalement les flux API (smoke/E2E) et la logique d’analyse.

## Scalabilité et extensions

- Base de données: activer MySQL via `MYSQL_DSN` si besoin.

## Intégration inter‑services

Le projet a été simplifié: plus de bridge ni de microservice séparé. Tout
vit dans une seule API pour éviter les doublons.

## Points de vigilance / limites actuelles

- Embeddings « stub » par défaut (sans modèle ML) → acceptable pour tests/démo; activer ST pour une qualité réelle.
- Recherche fallback linéaire (O(N)) si FAISS absent → non‑scalable au delà de jeux moyens.
- Heuristiques simples pour recommandations/explications/parcours → à remplacer par modèles/graphes de compétences pour la prod.
- Front statique non intégré au flux d’authentification; les écrans UI complets ne sont pas fournis ici.
- Sécurité « dev‑friendly »: pas de gestion de CORS/ratelimiting/observabilité avancée out‑of‑the‑box.

---

Références rapides:
- API: `solution/backend/app/main.py`
- Template Plan: `solution/backend/app/plans/templates/plan.md.j2`
- Requirements: `solution/backend/requirements.txt`
