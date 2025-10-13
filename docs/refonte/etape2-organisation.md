# Refonte Pathfinder — Étape 2 : Organisation du nouveau squelette

Objectif : préparer la future arborescence et les conventions avant migrations effectives.

## 1. Arborescence cible proposée

```
projet/
├── site/
│   ├── Back-end/
│   │   ├── app/               # code FastAPI restructuré
│   │   │   ├── api/           # routeurs par domaine (auth, assessments, …)
│   │   │   ├── services/      # logique métier (reco, analyse, paiements, plans)
│   │   │   ├── core/          # config, sécurité, dépendances
│   │   │   ├── db/            # modèles, session
│   │   │   ├── schemas/       # Pydantic (entrées/sorties)
│   │   │   └── utils/         # helpers transverses (erreurs, logs)
│   │   ├── tests/             # tests API + intégration
│   │   └── pyproject.toml     # définition dépendances backend
│   └── Front-end/
│       ├── public/            # HTML statiques, assets
│       ├── src/               # JS modules, CSS, composants
│       ├── package.json       # scripts build/dev
│       └── README.md          # doc front
├── solution/
│   └── App/
│       ├── services/          # orchestrations (analyse, génération plan)
│       ├── adapters/          # connecteurs (OpenAI, stockage)
│       ├── data/              # jeux d’échantillons, schémas
│       └── README.md
├── base-de-donnee/
│   ├── generateur-de-donnees/ # ancien `Back-end/generateur`
│   └── output/                # profils générés (JSONL/CSV décrits)
├── docs/
│   ├── refonte/               # roadmap refonte
│   └── …
├── scripts/                   # utilitaires CLI (seed, doctor, build)
├── Makefile                   # wrappers (setup/dev/test)
└── README.md                  # guide général (renouvelé)
```

## 2. Mapping (ancien → nouveau)

| Ancien chemin | Nouveau chemin | Notes |
| --- | --- | --- |
| `solution/backend/app/*` | `site/Back-end/app/*` | découper en api/services/core/db/utils selon règles ci-dessous |
| `solution/backend/tests` | `site/Back-end/tests` | renommer les modules de test, adapter imports |
| `Front-end/*` | `site/Front-end/public` + `site/Front-end/src` | isoler JS (démo, quiz) en modules, CSS en fichiers dédiés |
| `Back-end/generateur/*` | `base-de-donnee/generateur-de-donnees/*` | documenter entrée/sortie, intégrer README |
| `solution/testing/data/profiles_sample.json` | `base-de-donnee/output/profiles_sample.json` | harmoniser avec générateur |
| `docs/stack-technique.md`, `docs/refonte/*` | reste dans `docs/` | mettre à jour une fois la structure migrée |

## 3. Conventions à adopter

### 3.1 Nommage & organisation
- Modules Python : snake_case, dossiers `api/`, `services/`, `core/`, `db/`, `schemas/`, `utils/`.
- Tests : `tests/test_<module>.py`, utilisation `pytest` + `httpx`.
- Codes d’erreur : centralisés dans `app/utils/error_codes.py`, référencés via Enum.

### 3.2 Documentation systématique
Pour chaque fichier :
- en-tête rappelant contenu, dépendances, liens vers autres modules.
- fonctions commentées selon modèle : but, fonctionnement, dépendances, erreur(s) prévues.
- variables clés commentées (docstring, annotations, ou commentaires ciblés).

### 3.3 Couche `App`
- `solution/App/services/` concentre logique métier partagée (analyse, plan, paiement, profiling).
- Adapters (OpenAI, stockage) isolés sous `adapters/`.
- `data/` contient schémas (JSON, CSV) et documentation.

### 3.4 Infrastructure & scripts
- `scripts/` regroupe doctor, seed, import/export data, etc.
- Makefile à la racine wrappe `python3`, `uvicorn`, `npm` (si nécessaire).

## 4. Nettoyage pré-migration
- Supprimer (ou gitignore) `pathfinder.db`, `__pycache__`, `.pytest_cache`, `.DS_Store`.
- Vérifier que `Back-end/generateur/__pycache__` et artefacts similaires ne sont pas versionnés.
- Documenter dans README : comment recréer pathfinder.db (seed).

## 5. Travail à effectuer lors de la migration (Étapes 3+)
1. **Backend** : déplacer modules vers nouvelle structure, réécrire imports, mettre à jour tests.
2. **Front-end** : scinder assets, scripts, CSS ; prévoir build/dev (optionnel).
3. **Generateur** : déplacer scripts, générer README pour outputs.
4. **Docs** : renseigner chaque dossier (`README.md`) une fois déplacé.
5. **CI/Tests** : ajuster scripts (make, docter) selon nouveaux chemins.

## 6. Questions ouvertes / actions complémentaires
- Souhaite-t-on introduire `pyproject.toml` pour gérer dépendances par sous-projet ?
- Quelle solution pour packaging de `solution/App` (module installable ?).
- Faut-il prévoir un build front (npm) ou rester sur du statique servi ?
- Gestion des secrets (OPENAI_API_KEY) : variable d’environnement + fichier `.env.example` ?

---
Préparé le  … (Étape 2). Lors de l’étape 3, utiliser ce plan pour déplacer et réécrire les composants.
