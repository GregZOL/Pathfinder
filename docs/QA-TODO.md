# Étape 8 — Automatisation & QA

Objectif: disposer d’un setup reproductible, de tests automatisés (unitaires + e2e démo) et d’un diagnostic rapide (doctor).

## Commandes utiles

```
make setup       # installe les deps backend
make test        # tests backend + solution/App
make e2e         # tests end-to-end (pytest) uniquement
make demo-e2e    # exécute un flux démo contre l'API live
make doctor      # vérifications rapides (Python, deps, API/FE up, Node/npm)
```

## 8.1 Script setup/test, Makefile, target doctor

- [x] Script `scripts/setup.sh` (venv + pip install)
- [x] Script `scripts/test.sh` (tout lancer)
- [x] `Makefile` cibles: `setup`, `dev`, `test`, `clean`, `fe`
- [x] `doctor` (imports Python, Uvicorn, API health, Node/npm, front)
- [x] `doctor-py` (script Python: `scripts/doctor.py`)

## 8.2 Tests end-to-end (démo)

- [x] Pytest e2e: `projet/site/Back-end/tests/e2e/test_mvp_e2e.py`
- [x] Cible dédiée: `make e2e`
- [x] Script démo live: `scripts/e2e_demo.py` (`make demo-e2e`)

## 8.3 To‑do / Suivi

- [ ] Ajouter `lint`/`format` (ex: ruff/black) + cibles Makefile
- [ ] Activer `pre-commit` (black, ruff, end-of-file, trailing-whitespace)
- [ ] Couverture (`pytest --cov`) et seuil minimal (ex: 80%)
- [ ] Intégration continue (GitHub Actions): setup -> test -> e2e -> report
- [ ] Test DB MySQL (si `MYSQL_DSN`): workflow CI optionnel
- [ ] Scan de sécurité deps (pip-audit, safety) en CI
- [ ] Tests de perf basiques (smoke avec httpx, temps moyen)
- [ ] Tests front (si passage à bundler: vitest/playwright) — optionnel

Notes:
- L’e2e via Pytest utilise un TestClient (in-process). Le script `scripts/e2e_demo.py` valide le même flux contre un serveur live (`make dev`).
- Les données de démonstration sont en `projet/base-de-donnee/output/`.

