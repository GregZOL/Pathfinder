# Solution / App

Cette couche regroupe la logique métier mutualisée (analyse, plans, recommandations,
paiements, scoring MBTI…). Le backend FastAPI importe uniquement des wrappers
qui délèguent à ces services.

## Structure

```
projet/solution/App/
├── services/
│   ├── analysis.py           # comparaison profil ↔ profils de référence
│   ├── recommendation.py     # heuristique de suggestion métiers
│   ├── payments.py           # simulation de paiement
│   ├── assessments.py        # scoring MBTI
│   └── plans/
│       ├── generator.py      # rendu Markdown du plan individuel
│       └── templates/…       # templates Jinja2
├── adapters/                 # connecteurs externes (À FAIRE, ex: OpenAI)
├── data/                     # jeux de données spécifiques (À compléter)
└── tests/
    └── test_services.py      # tests unitaires des services
```

## Utilisation

Dans le backend :
```python
from projet.solution.App.services import compare_profiles, generate_plan
```

Les wrappers `projet/site/Back-end/app/services/*.py` exposent ces fonctions en
masquant la hiérarchie.

## Tests

```
PYTHONPATH=.:projet/site/Back-end python3 -m pytest -q projet/solution/App/tests
```

## TODO
- Ajouter des adapters (OpenAI, stockage externe) dans `adapters/`.
- Documenter les schémas des données consommées / produites.
- Étendre les tests pour couvrir des scénarios edge cases.
