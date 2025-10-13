# Générateur de données Pathfinder

Scripts pour produire des profils factices (façon "LinkedIn") utilisés par la refonte.

## Organisation

```
projet/base-de-donnee/generateur-de-donnees/
├── generator.py          # script principal (CLI)
├── config.py             # paramètres globaux
├── dictionaries.py       # dictionnaires métiers/skills/etc.
├── assemble*.py          # helpers pour assembler des exports
├── parts/                # modules métiers (education, experiences…)
└── utils/                # outils (dates, tirages, villes…)
```

## Prérequis

- Python >= 3.10
- Dépendances : uniquement la stdlib (pas de requirements externes)

## Utilisation rapide

```bash
cd projet/base-de-donnee/generateur-de-donnees
python3 generator.py -n 200 --seed 42 --out ../output/profiles
# ou directement : `make generate-data NUM=200 SEED=42`
```

### Arguments principaux

- `-n / --num` : nombre de profils à générer (par défaut `config.DEFAULT_N`).
- `--seed` : graine pour des résultats déterministes.
- `--out` : dossier de sortie (CSV + JSONL).
- `--min-exp-months` : expérience cumulée cible (optionnel).

## Outputs

Les fichiers générés peuvent être stockés dans `projet/base-de-donnee/output/`
avec la structure suivante :

```
output/
├── catalog/         # données catalogue (occupations, pathways, resources)
├── assessments/     # données MBTI (questions, etc.)
└── profiles/        # jeux de profils générés (.jsonl, .json)
    ├── profiles.jsonl       # 1 profil par ligne (schéma cf. output/README.md)
    ├── joined.csv           # vue agrégée (id, industry, skills…)
    └── all_in_one.csv       # profil complet (expériences, formations, etc.)
```

Voir `output/README.md` pour le schéma détaillé (champs des JSON/CSV).

## Notes
- Les profils .jsonl produits par `generator.py` suivent le schéma décrit dans `output/README.md`.
- Adapter `config.py` et les modules `parts/` pour enrichir les scénarios (ex: nouvelles industries).
- Pour automatiser : `make generate-data NUM=200 SEED=42`
