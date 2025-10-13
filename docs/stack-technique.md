# Stack technique — Pathfinder

Ce document présente la stack technique du dépôt Pathfinder et explique, en détail, les rôles de chaque composant. L’objectif est de permettre à un·e développeur·euse de comprendre rapidement l’architecture, les dépendances clés et les flux principaux.

## Vue d’ensemble (état de transition)

- API FastAPI actuelle: `projet/site/Back-end/app/main.py` (anciennement `solution/backend/app/main.py`).
- Générateur de données (déplacé): `projet/base-de-donnee/generateur-de-donnees/`.
- Jeux de données partagés: `projet/base-de-donnee/output/` (catalogue, MBTI, profils).
- Front-end statique: `projet/site/Front-end/`.
- Orchestration locale via `Makefile` (simplifié) à la racine.

## Back-end MVP (FastAPI + SQLAlchemy)

- Entrée de l’application: `projet/site/Back-end/app/main.py`
  - Routeurs montés: `auth`, `assessments`, `catalog`, `recommendation`, `plans`, `admin`, `payments`, `analysis`.
  - Démarrage: création des tables + seed automatique du catalogue.
- Configuration: `projet/site/Back-end/app/core/config.py`
  - Variables: `ENV/ENV_NAME`, `SECRET_KEY`, `JWT_EXP_HOURS`, `BETA_CODE`, `MYSQL_DSN` (optionnel), `OPENAI_API_KEY`.
- Sécurité/JWT: `projet/site/Back-end/app/core/security.py`
  - Hash de mots de passe via `passlib[bcrypt]`.
  - Tokens JWT signés avec `python-jose` (algorithme HS256), dépendance `get_current_user`.
- Base de données: `projet/site/Back-end/app/db/session.py`
  - Par défaut SQLite (`sqlite:///./pathfinder.db`), MySQL si `MYSQL_DSN` est défini.
  - ORM SQLAlchemy; `SessionLocal`, `Base`, dépendance `get_db`.
- Modèles ORM: `projet/site/Back-end/app/db/models.py`
  - `User`, `UserProfile`, `AssessmentResult`, `Occupation`, `PathwayTemplate`, `PersonalizedPlan`, `EventAudit`.
  - Champs JSON stockés en `TEXT` (helper `JSONText` pour sérialisation/désérialisation).
- Catalogue & données statiques: `projet/site/Back-end/app/services/catalog.py`
  - Service de seed et recherche: `service.py` (lit `base-de-donnee/output/catalog/*.json`).
  - Routes REST: `routes.py` (liste, recherche, détail d’un métier/occupation).
- Évaluation (MBTI-like): `projet/site/Back-end/app/api/assessments.py`
  - `routes.py`: expose les questions (`base-de-donnee/output/assessments/mbti_v1.json`) et la correction; persiste un `AssessmentResult`, met à jour `UserProfile.last_mbti_code`.
  - `scoring.py`: logique de scoring.
- Recommandation (heuristique transparente): `projet/site/Back-end/app/api/recommendation.py`
  - Combine traits MBTI, intérêts et forces avec les métadonnées des occupations (skills, softskills, tags) pour un score 0–100.
  - Journalise un événement via la télémétrie.
- Plans personnalisés (Jinja2): `projet/site/Back-end/app/api/plans.py` + `services/plans/generator.py`
  - `generator.py`: rendu d’un plan Markdown à partir d’un template `plan.md.j2` et règles simples contextuelles.
  - `routes.py`: prévisualisation (`/plans/preview`) et déverrouillage (`/plans/unlock`, code bêta via `BETA_CODE`), persistance `PersonalizedPlan`.
- Recommandations, plans, paiements s’appuient sur `projet/solution/App/services/*` pour la logique métier.
- Administration: `projet/site/Back-end/app/api/admin.py`
  - Seed du catalogue (JSON fourni ou données embarquées) et bootstrap d’un ADMIN si nécessaire.
- Télémétrie minimale: `projet/site/Back-end/app/services/telemetry.py`
  - Insère des événements (type, payload, user_id) en base (`events_audit`).

Dépendances clés (fichier `projet/site/Back-end/requirements.txt`):
- `fastapi`, `uvicorn`, `pydantic<3`, `SQLAlchemy`, `passlib[bcrypt]`, `python-jose`, `jinja2`, `python-multipart`, `pytest`, `httpx`.

## Générateur de données (profils factices)

- Emplacement: `base-de-donnee/generateur-de-donnees/`
  - Script principal: `generator.py` — génère des CSV et un `profiles.jsonl` aligné sur `LinkedInProfileIn`.
  - Modules d’assemblage: `parts/` (education, experiences, skills, certifications, languages, projects, mbti), `utils/` (villes, tirage pondéré, bridges), `dictionaries.py`.
  - Sans dépendances externes (stdlib).

## Front-end statique (MBTI)

- Emplacement: `projet/site/Front-end/`
  - `public/` : `index.html`, `test.html`, assets.
  - `src/` : `style.css`, `questions.js`, `demo.js`.
  - Calcul des axes/du type MBTI côté client; pas d’appel obligatoire au back-end.
  - Bundler Vite prêt (`package.json`, `vite.config.js`).

## Exécution locale et scripts

- `Makefile` (simplifié) à la racine:
  - `make setup` pour installer les dépendances backend
  - `make dev` pour lancer l’API en hot-reload
  - `make test` pour la suite de tests backend
  - `make fe` pour servir le front statique sur `:8080`

## Configuration et variables d’environnement

- MVP (`projet/site/Back-end/app/core/config.py`):
  - `ENV/ENV_NAME`, `SECRET_KEY`, `JWT_EXP_HOURS`, `BETA_CODE`, `MYSQL_DSN`.
  - `OPENAI_API_KEY` (optionnel) si intégration GPT.
  - Accès aux données partagées via `app/utils/paths.py` (`base-de-donnee/output`).
  - Base par défaut: SQLite local `projet/site/Back-end/pathfinder.db` (créé à la volée).
  

## Persistance des données

- MVP (SQLAlchemy):
  - SQLite (défaut) ou MySQL; tables pour utilisateurs, profil, résultats d’évaluations, catalogue (occupations, templates), plans, événements.

- Solution/App : logique métier partagée (`projet/solution/App/services/{analysis,recommendation,payments,assessments,plans}`) + tests (`projet/solution/App/tests`).
- Bundler front : `projet/site/Front-end/package.json` (`npm run dev`).
- Jeux de données partagés:
  - `base-de-donnee/output/catalog/*.json`
  - `base-de-donnee/output/assessments/mbti_v1.json`
  - `base-de-donnee/output/profiles/*.json`


## Sécurité et conformité

- Authentification JWT (HS256) et hachage bcrypt (`passlib`).
- Clé `SECRET_KEY` par défaut en dev: à surcharger en production.
- Rôles minimaux (USER/ADMIN) et endpoints admin protégés.
- Télémétrie simple (events audit) sans données sensibles; à compléter pour la production (PII, rétention, RGPD).

## Tests et qualité

- Tests `pytest` + clients `httpx`.
- Backend: `projet/site/Back-end/tests/`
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
- API: `projet/site/Back-end/app/main.py`
- Template Plan: `projet/site/Back-end/app/services/plans/templates/plan.md.j2`
- Requirements: `projet/site/Back-end/requirements.txt`
