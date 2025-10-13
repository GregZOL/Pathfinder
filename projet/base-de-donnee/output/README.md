# Jeux de données Pathfinder

Ce dossier regroupe les données consommées par le backend et les services d'analyse.

```
projet/base-de-donnee/output/
├── catalog/
│   ├── occupations.json
│   ├── pathways.json
│   └── resources.json
├── assessments/
│   └── mbti_v1.json
└── profiles/
    └── profiles_sample.json
```

## Schémas

### catalog/occupations.json
Liste d'objets :
```
{
  "id": int,
  "title": str,
  "industry": str | null,
  "skills": [str],
  "softskills": [str],
  "tags": [str]
}
```

### catalog/pathways.json
```
{
  "occupation_id": int,
  "steps": [str],
  "resources": [str]
}
```

### catalog/resources.json
```
{
  "title": str,
  "url": str,
  "tags": [str]
}
```

### assessments/mbti_v1.json
Tableau d'objets questions : `{"id": str, "text": str}`. L'ID suit le format `AXE_index` (EI, SN, TF, JP).

### profiles/profiles_sample.json
```
{
  "profile_id": str,
  "headline": str,
  "experiences": [{ "company": str, "title": str, "industry": str, "description": str }],
  "skills": [str],
  "education": [{ "school": str, "degree": str, "degree_type": str, "duration_years": int }],
  "industries": [str],
  "languages": [{ "language": str, "level": str }]
}
```

## Notes
- Les chemins sont résolus côté backend via `app/utils/paths.py`.
- Les scripts du générateur écrivent les profils JSONL/CSV dans ce dossier.
- Adapter les schémas selon vos besoins (documenter toute modification).
