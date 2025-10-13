# API & flux Pathfinder

## Flux principal : MBTI → Paiement → Analyse → Plan

1. **Inscription / authentification**
   - `POST /auth/register` : crée un compte et renvoie un JWT.
   - `POST /auth/login` : renvoie un JWT valide.

2. **MBTI**
   - `GET /assessments/mbti` : récupère la liste des questions (un JSON par item).
   - `POST /assessments/mbti/score` : envoie les réponses (mapping question_id -> valeur [-2..+2]) et obtient un code MBTI + totaux.

3. **Paiement (simulé)**
   - `POST /payments/checkout` : requiert un montant > 0 ; renvoie `{status: "paid", transaction_id}`.

4. **Recommandations**
   - `POST /recommendation/suggest` : envoie {mbti_code, interests, strengths}, obtient une liste de métiers (score + justification).

5. **Analyse**
   - `POST /analysis/compare` : compare le profil aux profils de référence, renvoie matches, études recommandées, entreprises, coût estimé.

6. **Plan**
   - `POST /plans/preview` : génère un aperçu markdown (non stocké).
   - `POST /plans/unlock` : nécessite `beta_code` correct → enregistre le plan complet.
   - `GET /plans/{id}` : récupère le plan stocké (si unlocked).

## Front-end (démo 1-clic)

Le front (section "Démo 1‑clic") enchaîne automatiquement les appels dans cet ordre et affiche:
- journal pas à pas (progression, log)
- plan Markdown + `json` complet
- repli hors-ligne si l'API ne répond pas.

## Utilitaires

- `GET /health`, `GET /health/details`
- Erreurs : format `{code, message, hint, context?}` (voir `docs/Error-codes.md`).
