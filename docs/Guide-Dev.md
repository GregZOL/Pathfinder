# Guide Développeur Pathfinder

## Architecture actuelle

```
projet/
├── site/
│   ├── Back-end/        # FastAPI (app, tests, pyproject)
│   └── Front-end/       # assets publics + src JS/CSS + bundler Vite
├── solution/
│   └── App/             # services métier mutualisés (analyse, plan, reco, paiement, MBTI)
└── base-de-donnee/
    ├── generateur-de-donnees/
    └── output/          # catalog, assessments, profiles, schémas
```

## Setup

```bash
make setup    # installe les deps backend
npm install --prefix projet/site/Front-end  # installe le bundler Vite (optionnel)
```

- Backend : `make dev` (http://127.0.0.1:8000/docs) 
- Front : `make fe` ou `npm run dev --prefix projet/site/Front-end`
- Tests : `make test` (backend + solution/App)

## Structure backend

- `app/main.py` : FastAPI + lifespan (seed DB).
- `app/api/` : routes (auth, assessments, catalog, recommendation, plans, admin, payments, analysis).
- `app/services/` : wrappers vers la logique `solution/App` + utilitaires.
- `app/schemas/` : Pydantic (inputs/outputs).
- `app/utils/paths.py` : localise les données (`projet/base-de-donnee/output`).

## Solution/App (logique métier)

- `services/analysis.py` : comparaison profils.
- `services/plans/generator.py` : rendu markdown + templates.
- `services/recommendation.py`, `payments.py`, `assessments.py`.
- Tests : `solution/App/tests/test_services.py`.

## Contribuer

- Ajouter les nouvelles fonctionnalités dans `solution/App` et n’exposer dans le backend que des wrappers.
- Documenter dans `/docs/refonte/` les tâches réalisées.
- Lancer `make test` avant commit.
