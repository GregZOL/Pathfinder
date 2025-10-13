# Front-end Pathfinder

Organisation :

```
projet/site/Front-end/
├── public/
│   ├── index.html      # accueil + démo 1-clic
│   ├── test.html       # questionnaire MBTI
│   └── pathfinder-logo.svg …
└── src/
    ├── style.css       # styles globaux (documentés)
    ├── questions.js    # rendu/questions/historique test MBTI
    └── demo.js         # flux démo 1-clic (API + repli hors ligne)
```

## Lancer en local

```bash
make fe
# ou via Vite (bundler intégré)
npm install
npm run dev
# ou encore
cd projet/site/Front-end
python3 -m http.server 8080
```

- Page principale : http://127.0.0.1:8080/public/index.html
- Page test MBTI : http://127.0.0.1:8080/public/test.html
- API attendue : http://127.0.0.1:8000 (make dev)

## Scripts & assets

- `src/questions.js` : rend le questionnaire, calcule le code MBTI, gère l'historique local.
- `src/demo.js` : enchaîne le flux API (inscription → paiement → analyse → plan) avec repli hors-ligne.
- `src/style.css` : design tokens, composants et utilitaires.
- `package.json` / `vite.config.js` : configuration du bundler (Vite).

## TODO
- Finaliser le bundle (Vite installé après `npm install`) pour servir sans préfixe `/public`.
- Exposer un mode sombre et un feedback visuel pour l'étape paiement.
