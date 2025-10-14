# Pathfinder — Refonte en cours

## Structure

```
projet/
  site/
    Back-end/             # FastAPI (routes, services proxy, tests)
    Front-end/            # HTML/CSS/JS + bundler Vite
  solution/
    App/                  # logique métier (analyse, plans, reco, paiement, MBTI)
  base-de-donnee/
    generateur-de-donnees/
    output/               # données catalog/assessments/profiles
```

## Guides

- `docs/Guide-Dev.md`
- `docs/Guide-Ops.md`
- `docs/API-flux.md`
- `docs/Error-codes.md`

## Commandes principales

```bash
make setup          # installe les dépendances backend
make dev            # lance l'API (http://127.0.0.1:8000)
make fe             # sert le front (http://127.0.0.1:8080/public/index.html)
make test           # tests backend + solution/App
make e2e            # tests e2e (pytest e2e)
make demo-e2e       # démo e2e contre l'API live
make generate-data  # génère des profils factices (NUM/SEED paramétrables)
make doctor         # diagnostic rapide (python, deps, API)
```

## Liens utiles

- Documentation refonte : `docs/refonte/`
- Stack technique : `docs/stack-technique.md`
- Données : `projet/base-de-donnee/output/README.md`
