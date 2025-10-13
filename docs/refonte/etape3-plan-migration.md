# Refonte Pathfinder — Étape 3 : Plan de migration détaillé

Ce plan découpe la migration en sous-tâches concrètes à exécuter module par module. Chaque action devra être cochée (✅) une fois réalisée.

## 1. Backend (vers `projet/site/Back-end/app`)

### 1.1 Structure interne
- [x] Créer sous-dossiers `api/`, `services/`, `core/`, `db/`, `schemas/`, `utils/`.
- [x] Migrer `config.py`, `security.py` → `core/` (adapter imports).
- [x] Migrer `session.py`, `models.py` → `db/`.
- [x] Migrer routes FastAPI :
  - `users`, `assessments`, `catalog`, `recommendation`, `plans`, `admin`, `payments`, `analysis` → `api/<module>.py`.
- [x] Migrer logique métier (`generator`, `analysis/service`, `telemetry`, etc.) vers `services/`.
- [x] Créer `schemas/` Pydantic pour inputs/outputs (users, assessments, catalog, plans, payments, analysis).
- [x] Centraliser utilitaires (`error_handling`, `error_codes`, `paths`) dans `utils/`.
- [x] Mettre à jour imports relatifs + tests.

### 1.2 Tests
- [x] Déplacer `solution/backend/tests` → `projet/site/Back-end/tests`.
- [x] Adapter `PYTHONPATH` et doctests/fixtures aux nouveaux chemins.

### 1.3 Config & scripts
- [x] Ajouter `pyproject.toml` local pour backend.
- [x] Mettre à jour `Makefile` pour utiliser nouveaux chemins.

## 2. Front-end (vers `projet/site/Front-end`)

- [x] Déplacer HTML/CSS/JS vers `public/` ou `src/` selon besoin.
- [x] Externaliser scripts (`questions.js`, `demo.js`) en modules dans `src/`.
- [x] Ajouter `README.md` décrivant build/usage.
- [ ] (Optionnel) Initialiser `package.json` pour bundler si nécessaire.

## 3. Générateur & données (vers `base-de-donnee/`)

- [x] Déplacer code du générateur → `projet/base-de-donnee/generateur-de-donnees`.
- [x] Documenter les scripts et outputs (`README`).
- [x] Classer données générées dans `base-de-donnee/output` (sous-dossiers `catalog/`, `assessments/`, `profiles/`).
- [x] Mettre à jour le backend pour pointer vers ces nouveaux emplacements via utilitaire `paths`.

- ## 4. Solution / App
- [x] Créer structure `projet/solution/App` (services, adapters, data).
- [x] Migrer la logique partagée (analyse, plans, recommandations, paiements, scoring MBTI).
- [x] Documenter comment le backend appelle `solution/App` (README).
- [x] Ajouter tests unitaires `projet/solution/App/tests`.

## 5. Documentation

- [ ] Mettre à jour `README.md` racine (nouvelle structure, instructions).
- [ ] Mettre à jour `docs/stack-technique.md` (références actualisées).
- [ ] Ajouter README pour chaque dossier racine (`site/Back-end`, `site/Front-end`, `solution/App`, `base-de-donnee`).

## 6. Scripts & CI

- [ ] Créer `scripts/doctor.py`, `scripts/seed.py`, etc., ou adapter existants.
- [ ] Ajuster pipeline tests (Makefile / CI) aux nouveaux chemins.

---

Ce plan servira de check-list pour la suite de la refonte.
