/**
 * =============================================================
 * File: projet/site/Front-end/src/demo.js
 * Contenu : flux "démo 1-clic" (inscription → test → paiement → analyse → plan).
 * Dépend de : API backend (http://127.0.0.1:8000), DOM de index.html, clipboard API.
 * Liens : sauvegarde l'URL backend dans localStorage (clé PF_BASE_URL).
 * =============================================================
 */

(function () {
  /** Codes d'erreur pour faciliter le diagnostic dans la console. */
  const ERRORS = {
    NETWORK: 'DEMO-NETWORK',
    FLOW: 'DEMO-FLOW',
    CLIPBOARD: 'DEMO-CLIPBOARD'
  };

  /** Raccourci de sélection d'éléments. */
  const $ = (sel) => document.querySelector(sel);

  /**
   * Récupération des éléments clés de l'interface.
   * Chaque constante est documentée pour rappeler son rôle.
   */
  const btnRun = /** @type {HTMLButtonElement|null} */ ($('#btnOneClick'));      // Bouton qui déclenche la démo 1-clic.
  const btnReset = /** @type {HTMLButtonElement|null} */ ($('#btnClear'));        // Bouton de remise à zéro.
  const btnCopy = /** @type {HTMLButtonElement|null} */ ($('#btnCopyPlan'));      // Bouton copie du plan.
  const btnDownload = /** @type {HTMLButtonElement|null} */ ($('#btnDownloadPlan')); // Bouton téléchargement Markdown.
  const barEl = /** @type {HTMLDivElement|null} */ ($('#demoBar'));               // Barre de progression interne.
  const pctEl = /** @type {HTMLSpanElement|null} */ ($('#demoPct'));              // Pourcentage affiché.
  const logEl = /** @type {HTMLDivElement|null} */ ($('#demoLog'));               // Journal d'événements.
  const planEl = /** @type {HTMLPreElement|null} */ ($('#demoPlan'));             // Contenu du plan.
  const detailsEl = /** @type {HTMLPreElement|null} */ ($('#demoDetails'));       // Détails JSON (diagnostic).
  const alertEl = /** @type {HTMLDivElement|null} */ ($('#demoAlert'));           // Alerte visible en cas d'erreur.
  const backendUrlInput = /** @type {HTMLInputElement|null} */ ($('#backendUrl')); // Champ URL backend (optionnel).

  if (!btnRun || !barEl || !pctEl || !logEl || !planEl) {
    console.warn('[Démo] éléments requis introuvables, abandon.');
    return;
  }

  /**
   * Met à jour la barre de progression visuelle.
   * @param {number} pct Nombre entre 0 et 100.
   */
  function setProgress(pct) {
    const value = Math.max(0, Math.min(100, Math.round(pct)));
    barEl.style.width = `${value}%`;
    pctEl.textContent = `${value}%`;
  }

  /**
   * Ajoute une ligne au journal avec timestamp.
   * @param {string} message Texte à afficher.
   */
  function appendLog(message) {
    const stamp = new Date().toISOString().replace('T', ' ').slice(0, 19);
    logEl.textContent += `\n[${stamp}] ${message}`;
    logEl.scrollTop = logEl.scrollHeight;
  }

  /**
   * Désactive ou réactive les boutons d'action (démo, reset, copie...).
   * @param {boolean} disabled true pour désactiver.
   */
  function toggleActions(disabled) {
    btnRun.disabled = disabled;
    btnReset && (btnReset.disabled = disabled);
    btnCopy && (btnCopy.disabled = disabled);
    btnDownload && (btnDownload.disabled = disabled);
  }

  /**
   * Nettoie l'affichage : progression, logs, plan, détails, alerte.
   */
  function resetUI() {
    setProgress(0);
    logEl.textContent = '';
    planEl.textContent = '';
    if (detailsEl) detailsEl.textContent = '';
    if (alertEl) {
      alertEl.style.display = 'none';
      alertEl.textContent = '';
    }
  }

  /**
   * Retourne l'URL de base du backend (champ + localStorage + valeur par défaut).
   */
  function getBaseUrl() {
    const saved = backendUrlInput?.value || localStorage.getItem('PF_BASE_URL') || 'http://127.0.0.1:8000';
    try {
      const normalized = new URL(saved).toString().replace(/\/$/, '');
      return normalized;
    } catch {
      return 'http://127.0.0.1:8000';
    }
  }

  /**
   * Persist le backend choisi par l'utilisateur dans localStorage.
   */
  function persistBaseUrl(value) {
    try {
      const normalized = new URL(value).toString();
      localStorage.setItem('PF_BASE_URL', normalized);
      appendLog('URL backend mémorisée.');
    } catch {
      appendLog('URL invalide, non mémorisée.');
    }
  }

  /**
   * Appel générique vers le backend (GET/POST...).
   * - Ajoute automatiquement le token JWT si fourni.
   * - Génère une erreur enrichie (code, hint) en cas d’échec.
   */
  async function callApi(method, path, body, token) {
    const url = `${getBaseUrl()}${path}`;
    const headers = { 'Content-Type': 'application/json' };
    if (token) headers.Authorization = `Bearer ${token}`;
    const response = await fetch(url, {
      method,
      headers,
      body: body ? JSON.stringify(body) : undefined
    });
    if (!response.ok) {
      let detail = null;
      try { detail = await response.json(); } catch { /* ignore */ }
      const code = detail?.code || `${ERRORS.NETWORK}-${response.status}`;
      const message = detail?.message || `HTTP ${response.status}`;
      const hint = detail?.hint || '';
      const error = new Error(`${method} ${path} -> ${message}`);
      error.code = code;
      error.hint = hint;
      throw error;
    }
    return response.json();
  }

  /** Vérifie rapidement que le backend répond. */
  async function backendUp() {
    try {
      await callApi('GET', '/health');
      return true;
    } catch {
      return false;
    }
  }

  /**
   * Affiche des données factices lorsqu'aucune API n'est disponible.
   */
  function runOfflineDemo() {
    const email = `offline_demo_${Date.now()}@example.com`;
    const mbti = 'INTJ-A';
    const suggestions = [
      { id: 101, title: 'Développeur Web', score: 87, justification: 'compétences alignées, intérêts correspondants' },
      { id: 102, title: 'Analyste Données', score: 78, justification: 'compétences alignées' },
      { id: 103, title: 'Intégrateur Front', score: 65, justification: 'intérêts correspondants' }
    ];
    const fakePayment = { status: 'paid', transaction_id: 'offline-demo' };
    const analysis = {
      matches: [
        { profile_id: 'sample-001', headline: 'Étudiant passionné de data et python', score: 0.75, matching_keywords: ['python', 'sql'] }
      ],
      recommended_studies: ['Licence Informatique — Université X'],
      recommended_companies: ['Projet perso'],
      estimated_cost: 9000
    };
    const plan = `# Parcours individualisé — Développeur Web\n\nProfil: ${mbti} | Date: ${(new Date()).toISOString().slice(0,10)}\n\n## Objectif (6–12 mois)\n- Accéder à un rôle de Développeur Web\n\n## Étapes 7/30/90 jours\n- 7 jours: Choisir 2 ressources et démarrer un mini-projet.\n- 30 jours: Réaliser 1 projet portfolio + publication LinkedIn.\n- 90 jours: Candidater à 5 stages/alternances ciblés.\n\n## Ressources recommandées\n- OpenClassrooms — https://openclassrooms.com\n- MDN Web Docs — https://developer.mozilla.org\n`;

    appendLog('Mode hors‑ligne: affichage de résultats factices.');
    appendLog(`Utilisateur: ${email}`);
    appendLog(`Type MBTI: ${mbti}`);
    appendLog(`Suggestions: ${suggestions.map((s) => `${s.title} (${s.score})`).join(', ')}`);
    planEl.textContent = plan;
    if (detailsEl) {
      detailsEl.textContent = JSON.stringify({
        offline: true,
        user: { email },
        mbti,
        recommendations: suggestions,
        payment: fakePayment,
        analysis,
        plan_text: plan
      }, null, 2);
    }
    setProgress(100);
  }

  /**
   * Exécute la démo complète (backend en ligne).
   */
  async function runOnlineDemo() {
    setProgress(5);
    appendLog('Backend détecté. Lancement de la démo…');

    // 1) Inscription
    const email = `user${Date.now()}@example.com`;
    const password = 'demo1234';
    const reg = await callApi('POST', '/auth/register', { email, password });
    const token = reg.access_token;
    appendLog('Inscription OK.');
    setProgress(15);

    // 2) Profil utilisateur
    const me = await callApi('GET', '/auth/me', null, token);
    appendLog(`Connecté: ${me.email}`);
    setProgress(30);

    // 3) MBTI
    const questions = await callApi('GET', '/assessments/mbti');
    const answers = Object.fromEntries((questions.items || []).map((q) => [q.id, 1]));
    const scored = await callApi('POST', '/assessments/mbti/score', { answers }, token);
    appendLog(`Résultat MBTI: ${scored.code}`);
    setProgress(45);

    // 4) Paiement simulé
    const payment = await callApi('POST', '/payments/checkout', { amount: 49 }, token);
    appendLog(`Paiement validé (transaction ${payment.transaction_id.slice(0, 8)}…)`);
    setProgress(55);

    // 5) Occupation
    const occupations = await callApi('GET', '/catalog/occupations');
    if (!Array.isArray(occupations) || occupations.length === 0) {
      throw new Error('Catalogue vide');
    }
    const occupation = occupations[0];
    appendLog(`Métier cible: ${occupation.title}`);
    setProgress(65);

    const interests = ['web', 'data'];
    const strengths = ['python', 'sql'];

    // 6) Recommandations
    const recos = await callApi('POST', '/recommendation/suggest', {
      mbti_code: scored.code,
      interests,
      strengths
    }, token);
    appendLog(`Recommandations: ${(recos || []).slice(0, 3).map((r) => `${r.title} (${r.score})`).join(', ')}`);
    setProgress(75);

    // 7) Analyse profils référence
    const analysis = await callApi('POST', '/analysis/compare', {
      mbti_code: scored.code,
      interests,
      strengths
    }, token);
    appendLog(`Analyse: ${analysis.matches.length} correspondances, coût estimé ≈ ${Math.round(analysis.estimated_cost)} €.`);
    setProgress(85);

    // 8) Plan
    const preview = await callApi('POST', '/plans/preview', { occupation_id: occupation.id }, token);
    const unlocked = await callApi('POST', '/plans/unlock', { beta_code: 'PF-BETA-2025', occupation_id: occupation.id }, token);
    const plan = await callApi('GET', `/plans/${unlocked.id}`, null, token);
    planEl.textContent = plan.plan_text || preview.preview_text || '(plan vide)';
    if (detailsEl) {
      detailsEl.textContent = JSON.stringify({
        user: me,
        mbti: scored,
        payment,
        occupation,
        recommendations: recos,
        analysis,
        plan_preview: preview,
        plan
      }, null, 2);
    }
    appendLog('Plan généré.');
    setProgress(100);
  }

  /**
   * Lance la démonstration (online ou offline selon disponibilité).
   */
  async function runDemo() {
    resetUI();
    toggleActions(true);
    try {
      const available = await backendUp();
      if (!available) {
        runOfflineDemo();
        return;
      }
      await runOnlineDemo();
    } catch (error) {
      const code = error?.code || ERRORS.FLOW;
      const message = error?.message || 'Erreur inconnue';
      const hint = error?.hint || 'Vérifiez que le backend est lancé.';
      appendLog(`Erreur (${code}) : ${message}`);
      if (alertEl) {
        alertEl.style.display = 'block';
        alertEl.textContent = `Erreur (${code}) — ${message}. ${hint}`;
      }
      runOfflineDemo();
    } finally {
      toggleActions(false);
    }
  }

  /** Copie le plan dans le presse-papiers. */
  async function copyPlan() {
    try {
      await navigator.clipboard.writeText(planEl.textContent || '');
      appendLog('Plan copié dans le presse‑papiers.');
    } catch (error) {
      appendLog('Copie impossible (presse‑papiers non disponible).');
      console.error(ERRORS.CLIPBOARD, error);
    }
  }

  /** Télécharge le plan courant en Markdown. */
  function downloadPlan() {
    const text = planEl.textContent || '# Plan vide';
    const blob = new Blob([text], { type: 'text/markdown;charset=utf-8' });
    const url = URL.createObjectURL(blob);
    const link = document.createElement('a');
    link.href = url;
    link.download = 'plan_pathfinder.md';
    document.body.appendChild(link);
    link.click();
    URL.revokeObjectURL(url);
    link.remove();
    appendLog('Plan téléchargé (.md).');
  }

  /** Bind des événements DOM. */
  function bindEvents() {
    btnRun.addEventListener('click', runDemo);
    btnReset?.addEventListener('click', () => {
      resetUI();
      setProgress(0);
    });
    btnCopy?.addEventListener('click', copyPlan);
    btnDownload?.addEventListener('click', downloadPlan);
    backendUrlInput?.addEventListener('change', (event) => {
      persistBaseUrl(event.target.value.trim());
    });
    if (backendUrlInput) {
      const saved = localStorage.getItem('PF_BASE_URL');
      if (saved) backendUrlInput.value = saved;
    }
  }

  // Initialisation
  resetUI();
  bindEvents();
})();
