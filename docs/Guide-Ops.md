# Guide Ops Pathfinder

## Lancer en local

```bash
make setup    # installe le backend
make dev      # lance l'API (http://127.0.0.1:8000)
make fe       # lance le front (http://127.0.0.1:8080/public/index.html)
```

## Tests / diagnostics

```bash
make test       # backend + solution/App
make e2e        # end-to-end tests only (pytest e2e)
make demo-e2e   # live demo flow against the running API
make doctor     # vérifications rapides (python, deps, API up)
```

## Génération de données

```bash
make generate-data NUM=200 SEED=42
```

Résultats dans `projet/base-de-donnee/output/`.

## Variables d’environnement

- `BETA_CODE` (par défaut `PF-BETA-2025`) : déverrouillage plan.
- `OPENAI_API_KEY` (optionnel) : intégration GPT future.
- `MYSQL_DSN` (optionnel) : utilisation d'une base MySQL au lieu de SQLite.

## API principales

- `POST /auth/register`, `POST /auth/login`, `GET /auth/me`
- `GET /assessments/mbti`, `POST /assessments/mbti/score`
- `POST /payments/checkout`
- `POST /recommendation/suggest`
- `POST /analysis/compare`
- `POST /plans/preview`, `POST /plans/unlock`, `GET /plans/{id}`

Voir `docs/API-flux.md` pour la description complète du flux MBTI → Paiement → Analyse → Plan.
