# Refonte Pathfinder — Étape 1 : Cartographie & Inventaire

Ce document dresse l’état des lieux du dépôt actuel afin de préparer la refonte complète.
Il répond aux objectifs de l’étape 1 :

- recenser tous les éléments du projet ;
- décider ce que l’on garde / modifie / supprime ;
- repérer les dépendances, données et tests existants.

---

## 1. Inventaire global (dépôt racine)

| Chemin | Description rapide | Statut (refonte) | Commentaires / dépendances |
| --- | --- | --- | --- |
| `Makefile` | Targets dev/test/fe/clean/doctor (utilise `python3`) | GARDER (adapter) | Servira pour scripts unifiés post-refonte |
| `README.md` | Vue générale (à lire / remettre à jour) | MODIFIER | Fusionner avec doc refonte finale |
| `docs/` | Documentation (stack technique, refonte Étape 1 en cours) | GARDER | Ajouter roadmap refonte + docs par module |
| `pathfinder.db` | SQLite généré localement | SUPPRIMER (git) | Ignorer dans VCS, garder instructions pour recréer |
| `projet/site/Front-end/` | Site statique (index, CSS, JS, démo 1 clic) | GARDER (adapter) | Structure `public/` + `src/`, doc à compléter |
| `base-de-donnee/generateur-de-donnees/` | Générateur de données factices | MODIFIER | À documenter dans la nouvelle structure |
| `solution/` | Code MVP (backend FastAPI + tests) | MODIFIER | Recomposer selon nouvelle architecture (`projet/site/Back-end`, `solution/App`, etc.) |

---

## 2. Détails par composant

### 2.1 Backend actuel (`solution/backend`)

Sous-modules principaux et statut proposé :

| Module | Rôle actuel | Dépendances clés | Statut refonte | Actions |
| --- | --- | --- | --- | --- |
| `app/main.py` | Entrée FastAPI (routes, CORS, handlers erreurs) | FastAPI, modules internes | MODIFIER | Re-écrire pour nouvelle structure, docs complètes |
| `app/core/` | Config, sécurité | Pydantic, passlib, jose | GARDER (adapter) | Documenter variables, gérer `OPENAI_API_KEY` |
| `app/db/` | Connexion SQLAlchemy, ORM | SQLAlchemy | MODIFIER | Clarifier modèles, migrations possibles |
| `app/catalog/` | Service + routes catalogue métiers | JSON statiques | MODIFIER | Externaliser data, erreurs normalisées |
| `app/assessments/` | MBTI (questions, scoring) | JSON local | MODIFIER | Découpler logique scoring + données |
| `app/recommendation/` | Heuristique recos | Catalogue | MODIFIER | Prévoir injection scoring, doc fonction + erreurs |
| `app/plans/` | Génération plan Markdown + routes | Jinja2 | MODIFIER | Utiliser nouvelle couche analyse (GPT + profils) |
| `app/payments/` | Simulation paiement | UUID, erreurs | GARDER (adapter) | Rattacher au module App/Services |
| `app/analysis/` | Analyse vs profils generator | JSON sample | MODIFIER | Baser sur datasets/ App/ GPT |
| `app/admin/` | Seed admin/catalogue | SQLAlchemy | MODIFIER | Harmoniser erreurs |
| `app/telemetry/` | Logging basique events | DB | MODIFIER | Documenter + prévoir pipeline logs |
| `tests/` | smoke + e2e | pytest, httpx | MODIFIER | Refaire pour nouvelle API / structure |

### 2.2 Front-end (`projet/site/Front-end`)

- `public/` (`index.html`, `test.html`, assets) et `src/` (`style.css`, `questions.js`, `demo.js`).
- Dépend de l’API backend et d’un hébergement statique Python (`http.server`).
- **Statut** : GARDER (finitions) → prévoir bundler/package.json si besoin.

### 2.3 Générateur de données (`base-de-donnee/generateur-de-donnees`)

- Scripts pour créer des profils factices (CSV/JSONL) + modules d’assemblage.
- **Statut** : MODIFIER → documenter et harmoniser outputs (déjà déplacé sous `projet/base-de-donnee`).

### 2.4 Données & tests supplémentaires

- `solution/testing/` : données de test (`profiles_sample.json`) + README.
- **Statut** : MODIFIER → intégrer au nouveau dossier “base de donnée/output du générateur”.

---

## 3. Tests & données existantes

| Élément | Localisation | Statut | Actions |
| --- | --- | --- | --- |
| Tests backend | `solution/backend/tests` (smoke + e2e) | MODIFIER | Refonte selon nouvelles routes et erreurs |
| Données MBTI | `solution/backend/app/assessments/data/mbti_v1.json` | GARDER | Valider format, prévois doc |
| Catalogue métiers | `solution/backend/app/catalog/data/*.json` | GARDER (adapter) | Documenter schémas, prévoir updates |
| Profils échantillon | `solution/backend/app/data/profiles_sample.json` | MODIFIER | Harmoniser avec générateur (output) |
| Générateur | `Back-end/generateur` | MODIFIER | Documenter process, outputs, dépendances |

---

## 4. Décisions / actions prioritaires (pour Étape 2)

1. **Préparer la nouvelle arborescence** conformément au modèle demandé.
2. **Planifier le migration des modules** (backend → `site/Back-end`, etc.).
3. **Déplacer les données** (catalogue, MBTI, profils) vers un dossier central “base de donnée”.
4. **Mettre à jour la documentation** (README, stack-technique) pour alignement avec la refonte.
5. **Nettoyer les artefacts** (`pathfinder.db`, `__pycache__`, fichiers compilés) avant restructuration.

Ce document servira de référence pour les étapes suivantes.
