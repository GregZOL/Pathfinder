# Pathfinder — Test de personnalité (Front-end/test)

Objectif: page “Test de personnalité gratuit” 100% locale (HTML/CSS/JS), sans dépendances externes, accessible et responsive.

Contenu principal:
- Questionnaire paginé (20 affirmations, Likert 1..5) → 4 axes (E/I, S/N, T/F, J/P) → type 4 lettres.
- Progression, sauvegarde locale (localStorage), modal de résultats (focus trap).
- CTA: “Voir mon profil”, “Obtenir mon parcours individualisé (payant)”, “Explorer des métiers/industries”.
- API stubs intégrés (désactivables):
  - POST /api/test/submit → renvoie { type, axes }
  - POST /api/analysis/run → renvoie recommandations (exemple)

Fichiers:
- `index.html` — page principale (skip links, navbar, footer, sections, modal résultat)
- `styles.css` — styles locaux (system fonts)
- `app.js` — logique UI + scoring + stubs (aucune ressource externe)
- `i18n/fr.json` — libellés par défaut (FR)
- `__tests__/app.test.js` — tests unitaires (Jest) sur la logique pure
- `jest.config.js`, `package.json` — scaffolding de tests

Lancer localement:
- Ouvrez `Front-end/test/index.html` dans un navigateur.
- Aucun build requis.

Scoring (documenté):
- Chaque item ∈ {1..5}, centré autour de 3 (→ -2..+2) puis signé via `dir` sur l’axe.
- Somme par axe → signe (≥0 côté E/S/T/J, <0 côté I/N/F/P) → type 4 lettres.
- Barres d’axes: normalisation sur une plage approx. [-8..+8].

API stubs:
- `USE_API_STUBS = true` dans app.js active les réponses locales (offline). Pour utiliser un backend réel, désactivez et exposez les endpoints requis.

Tests:
- Placez-vous dans `Front-end/test` et installez:
  - `npm install`
  - `npm test`
- Les tests portent sur la logique pure (computeAxes/computeType/paginate) — UI tests additionnels possibles avec @testing-library/dom.

Accessibilité:
- Liens “Skip to content/footer”, focus visible, labels ARIA sur radiogroup, modal avec focus trap.

SEO/Perf:
- Métas FR (OpenGraph/Twitter), lazy-loading images, aucune ressource tierce.

Intégration navigation:
- Tests (gratuit) → cette page
- Mon profil → placeholder #profil
- Métiers & industries → #metiers (placeholder)
- Parcours individualisés (payant) → #parcours (placeholder)

