/**
 * =============================================================
 * File: projet/site/Front-end/src/questions.js
 * Contenu : logique du questionnaire MBTI (affichage, calcul, historique).
 * Dépend de : DOM de test.html, localStorage, aucune lib externe.
 * Liens : communique uniquement avec le navigateur (pas d'API).
 * =============================================================
 */

/**
 * Codes d'erreur simples pour faciliter le debug dans la console.
 * @type {{RENDER: string, COMPUTE: string, STORAGE: string}}
 */
const ERROR_CODES = {
  RENDER: 'FRONT-MBTI-RENDER',
  COMPUTE: 'FRONT-MBTI-COMPUTE',
  STORAGE: 'FRONT-MBTI-STORAGE'
};

/**
 * Banque de questions (texte, axe concerné, direction). Chaque objet est utilisé
 * par le rendu du formulaire et par le calcul des scores.
 * @type {{text:string, axis:'EI'|'SN'|'TF'|'JP', dir:1|-1}[]}
 */
const QUESTION_ITEMS = [
  { text: "Je retrouve spontanément de l'énergie en animant des réunions ou ateliers collectifs.", axis: 'EI', dir: +1 },
  { text: "Je préfère disposer d'un temps de réflexion individuelle avant de partager mes analyses.", axis: 'EI', dir: -1 },
  { text: "Je clarifie facilement mes idées en les exprimant à voix haute devant l'équipe.", axis: 'EI', dir: +1 },
  { text: "Je formule souvent mes propositions par écrit avant d'en discuter avec le collectif.", axis: 'EI', dir: -1 },
  { text: "Pour avancer sur un dossier, j'organise volontiers des séances de travail collaboratives.", axis: 'EI', dir: +1 },
  { text: "Je fonde mes décisions sur des données vérifiables et des faits concrets.", axis: 'SN', dir: +1 },
  { text: "Je détecte rapidement des schémas ou symboles qui dépassent les informations immédiates.", axis: 'SN', dir: -1 },
  { text: "Je suis à l'aise avec les procédures détaillées et les plans étape par étape.", axis: 'SN', dir: +1 },
  { text: "Je me projette facilement dans des scénarios futurs pour orienter mes choix.", axis: 'SN', dir: -1 },
  { text: "Lorsque j'évalue une solution, j'examine d'abord ses caractéristiques techniques et opérationnelles.", axis: 'SN', dir: +1 },
  { text: "Je privilégie des critères logiques même si la conclusion est exigeante pour les intéressés.", axis: 'TF', dir: +1 },
  { text: "Je veille à préserver l'harmonie relationnelle lorsque je formule un retour.", axis: 'TF', dir: -1 },
  { text: "Face à un désaccord, je recherche des indicateurs mesurables pour comparer les options.", axis: 'TF', dir: +1 },
  { text: "J'intègre systématiquement l'expérience des parties prenantes dans mes décisions.", axis: 'TF', dir: -1 },
  { text: "Il m'est difficile de partager un feedback sans proposer un accompagnement personnalisé.", axis: 'TF', dir: -1 },
  { text: "Je structure mes objectifs avec un calendrier précis et des étapes de validation.", axis: 'JP', dir: +1 },
  { text: "Je laisse une place importante aux opportunités de dernière minute dans mes projets.", axis: 'JP', dir: -1 },
  { text: "Je me sens rassuré·e lorsque les rôles et échéances sont clairement définis.", axis: 'JP', dir: +1 },
  { text: "Je conserve volontiers plusieurs options ouvertes avant de prendre un engagement final.", axis: 'JP', dir: -1 },
  { text: "Je préfère trancher rapidement afin de donner de la visibilité à l'équipe.", axis: 'JP', dir: +1 }
];

/**
 * Traductions conviviales pour les types MBTI utilisés dans la restitution.
 * @type {Record<string, string>}
 */
const TYPE_LABELS = {
  ENFJ: 'Coordinateur·rice inspirant·e',
  ENFP: 'Explorateur·rice empathique',
  ENTJ: 'Stratège directif·ve',
  ENTP: 'Innovateur·rice joueur·se',
  INFJ: 'Conseiller·ère visionnaire',
  INFP: 'Créatif·ve idéaliste',
  INTJ: 'Architecte analytique',
  INTP: 'Analyste curieux·se',
  ESFJ: 'Facilitateur·rice chaleureux·se',
  ESFP: 'Ambassadeur·rice enthousiaste',
  ESTJ: 'Organisateur·rice pragmatique',
  ESTP: 'Résolveur·se opportuniste',
  ISFJ: 'Protecteur·rice discret·e',
  ISFP: 'Créateur·rice paisible',
  ISTJ: 'Gestionnaire méthodique',
  ISTP: 'Artisan·e pragmatique'
};

/**
 * Descriptions succinctes pour enrichir la restitution.
 * @type {Record<string, string>}
 */
const TYPE_DESCRIPTIONS = {
  ENFJ: "Tu fédères, tu encourages et tu t'assures que tout le monde progresse ensemble.",
  ENFP: "Tu explores les possibles, tu insuffles de l'énergie et tu valorises les personnes.",
  ENTJ: "Tu structures les projets, tu vises l'efficacité et tu assumes les décisions.",
  ENTP: "Tu testes les idées, tu débats pour les faire mûrir et tu adores innover.",
  INFJ: "Tu donnes du sens, tu accompagnes et tu relies les actions à une vision globale.",
  INFP: "Tu défends les valeurs, tu crées avec authenticité et tu cherches l'alignement.",
  INTJ: "Tu planifies, tu analyses en profondeur et tu vises la cohérence stratégique.",
  INTP: "Tu investigues, tu montes des modèles et tu cherches la logique derrière les phénomènes.",
  ESFJ: "Tu facilites la collaboration, tu anticipes les besoins et tu apportes du soutien.",
  ESFP: "Tu crées des expériences concrètes, tu insuffles de l'enthousiasme et tu passes à l'action.",
  ESTJ: "Tu relies les objectifs à un plan clair, tu sécurises l'exécution et tu clarifies les rôles.",
  ESTP: "Tu gères les imprévus, tu aimes l'action immédiate et tu fais avancer les situations.",
  ISFJ: "Tu apportes stabilité et attention, tu sécurises l'environnement et tu gardes la mémoire.",
  ISFP: "Tu crées avec sensibilité, tu restes fidèle à tes valeurs et tu privilégies l'harmonie.",
  ISTJ: "Tu t'appuies sur les faits, tu garantis la fiabilité et tu aimes les procédures claires.",
  ISTP: "Tu troubleshootes avec sang-froid, tu optimises et tu apprends via l'expérimentation."
};

/**
 * Accès aux éléments DOM principaux. Chaque constante est commentée pour
 * rappeler son usage et son point d'appel.
 */
const formEl = /** @type {HTMLFormElement|null} */ (document.querySelector('#form')); // formulaire principal du test
const barEl = /** @type {HTMLDivElement|null} */ (document.querySelector('#bar'));   // barre interne de progression
const pctEl = /** @type {HTMLSpanElement|null} */ (document.querySelector('#pct'));  // pourcentage affiché
const submitBtn = /** @type {HTMLButtonElement|null} */ (document.querySelector('#btnSubmit')); // bouton validation
const resetBtn = /** @type {HTMLButtonElement|null} */ (document.querySelector('#btnReset'));   // bouton remise à zéro
const autoFillBtn = /** @type {HTMLButtonElement|null} */ (document.querySelector('#btnAutoFill')); // remplissage aléatoire
const againBtn = /** @type {HTMLButtonElement|null} */ (document.querySelector('#btnAgain')); // recommencer
const saveBtn = /** @type {HTMLButtonElement|null} */ (document.querySelector('#btnSave'));   // sauvegarde localStorage
const resultSection = document.querySelector('#result');  // section résultat
const typeLine = document.querySelector('#typeLine');     // affichage code MBTI
const descEl = document.querySelector('#desc');           // description textuelle
const facetEl = document.querySelector('#facet');         // axes détaillés
const historyList = document.querySelector('#history');   // historique localStorage

/** ID de la clé localStorage utilisée pour conserver l'historique. */
const STORAGE_KEY = 'pathfinder-mbti-history';

/** Nombre total de questions, utilisé par le calcul de progression. */
const TOTAL_QUESTIONS = QUESTION_ITEMS.length;

/**
 * Rend le questionnaire à partir de QUESTION_ITEMS.
 * - sert à l'affichage initial et aux remises à zéro.
 * - dépend de QUESTION_ITEMS, formEl.
 * - renvoie void (side-effects : DOM).
 */
function renderQuestions() {
  if (!formEl) {
    console.error(ERROR_CODES.RENDER, 'Formulaire introuvable');
    return;
  }
  formEl.innerHTML = '';
  QUESTION_ITEMS.forEach((item, index) => {
    const fieldset = document.createElement('fieldset');
    fieldset.className = 'question';

    const legend = document.createElement('legend');
    legend.className = 'sr-only';
    legend.textContent = `Question ${index + 1}`;
    fieldset.appendChild(legend);

    const title = document.createElement('h3');
    title.className = 'question__title';
    title.textContent = `${index + 1}. ${item.text}`;
    fieldset.appendChild(title);

    const scale = document.createElement('div');
    scale.className = 'scale';
    scale.setAttribute('role', 'radiogroup');
    scale.setAttribute('aria-label', 'Echelle 1 à 5');

    for (let value = 1; value <= 5; value += 1) {
      const label = document.createElement('label');
      label.className = 'scale__item';

      const input = document.createElement('input');
      input.type = 'radio';
      input.name = `q${index}`;
      input.value = String(value);
      input.required = true;
      input.dataset.axis = item.axis;
      input.dataset.dir = String(item.dir);

      label.appendChild(input);
      label.appendChild(document.createElement('span')).textContent = String(value);
      scale.appendChild(label);
    }

    fieldset.appendChild(scale);
    formEl.appendChild(fieldset);
  });
}

/**
 * Calcule le pourcentage de réponses complètes et active le bouton submit.
 * - dépend de formEl, submitBtn, barEl, pctEl.
 * - résultat attendu : mise à jour visuelle.
 */
function updateProgress() {
  if (!formEl || !submitBtn || !barEl || !pctEl) return;
  const answered = formEl.querySelectorAll('input[type="radio"]:checked').length;
  const pct = Math.round((answered / TOTAL_QUESTIONS) * 100);
  barEl.style.width = `${pct}%`;
  pctEl.textContent = `${pct}%`;
  submitBtn.disabled = answered !== TOTAL_QUESTIONS;
}

/**
 * Calcule le code MBTI à partir des réponses sélectionnées.
 * - dépend de formEl
 * - renvoie un objet { code, dims }
 */
function computeResult() {
  if (!formEl) throw new Error(`${ERROR_CODES.COMPUTE}: formulaire manquant`);
  const axesTotals = { EI: 0, SN: 0, TF: 0, JP: 0 };
  const inputs = formEl.querySelectorAll('input[type="radio"]:checked');
  inputs.forEach((input) => {
    const axis = input.dataset.axis;
    const dir = Number(input.dataset.dir || 0);
    const value = Number(input.value) - 3; // transforme 1..5 en -2..+2
    if (axis && axis in axesTotals) {
      axesTotals[axis] += dir * value;
    }
  });
  const code = [
    axesTotals.EI >= 0 ? 'E' : 'I',
    axesTotals.SN >= 0 ? 'S' : 'N',
    axesTotals.TF >= 0 ? 'T' : 'F',
    axesTotals.JP >= 0 ? 'J' : 'P'
  ].join('') + '-A';
  return { code, dims: axesTotals };
}

/**
 * Génère une description textuelle à partir du code MBTI.
 * - dépend de TYPE_LABELS et TYPE_DESCRIPTIONS.
 * - renvoie une chaîne de caractères.
 */
function describeType(code) {
  const base = code.split('-')[0];
  const label = TYPE_LABELS[base] || 'Profil à approfondir';
  const desc = TYPE_DESCRIPTIONS[base] || "Profil hybride : explore tes résultats et compare-les avec l'historique.";
  return `${label} — ${desc}`;
}

/**
 * Met à jour la section résultat avec les données calculées.
 */
function renderResult(result) {
  if (!resultSection || !typeLine || !descEl || !facetEl) return;
  resultSection.classList.remove('hidden');
  typeLine.textContent = result.code;
  descEl.textContent = describeType(result.code);
  facetEl.innerHTML = `
    <p class="mbti-description">
      EI : ${result.dims.EI.toFixed(1)} · SN : ${result.dims.SN.toFixed(1)} ·
      TF : ${result.dims.TF.toFixed(1)} · JP : ${result.dims.JP.toFixed(1)}
    </p>`;
}

/**
 * Sauvegarde le résultat dans localStorage et rafraîchit l'historique.
 */
function saveResult(result) {
  try {
    const history = JSON.parse(localStorage.getItem(STORAGE_KEY) || '[]');
    history.unshift({ code: result.code, date: new Date().toISOString() });
    localStorage.setItem(STORAGE_KEY, JSON.stringify(history.slice(0, 10)));
    renderHistory();
  } catch (error) {
    console.error(ERROR_CODES.STORAGE, error);
  }
}

/**
 * Affiche l'historique local (codes précédents).
 */
function renderHistory() {
  if (!historyList) return;
  const history = JSON.parse(localStorage.getItem(STORAGE_KEY) || '[]');
  historyList.innerHTML = '';
  history.forEach((item) => {
    const li = document.createElement('li');
    li.textContent = `${item.date.slice(0, 10)} · ${item.code}`;
    historyList.appendChild(li);
  });
}

/** Efface toutes les réponses et réinitialise l'affichage. */
function resetForm() {
  renderQuestions();
  updateProgress();
  if (resultSection) {
    resultSection.classList.add('hidden');
  }
}

/** Remplit le questionnaire de manière aléatoire (utile pour la démo). */
function autoFill() {
  if (!formEl) return;
  const inputs = formEl.querySelectorAll('input[type="radio"]');
  inputs.forEach((input, index) => {
    const groupIndex = Math.floor(index / 5);
    if (groupIndex < TOTAL_QUESTIONS) {
      const randomValue = Math.ceil(Math.random() * 5);
      const selector = `input[name="q${groupIndex}"][value="${randomValue}"]`;
      const target = formEl.querySelector(selector);
      if (target instanceof HTMLInputElement) target.checked = true;
    }
  });
  updateProgress();
}

/** Initialise les écouteurs d'événements pour le formulaire et les boutons. */
function bindEvents() {
  if (formEl) {
    formEl.addEventListener('input', updateProgress);
    formEl.addEventListener('submit', (event) => {
      event.preventDefault();
      try {
        const result = computeResult();
        renderResult(result);
        saveBtn?.removeAttribute('disabled');
      } catch (error) {
        console.error(ERROR_CODES.COMPUTE, error);
      }
    });
  }
  resetBtn?.addEventListener('click', resetForm);
  autoFillBtn?.addEventListener('click', autoFill);
  againBtn?.addEventListener('click', () => {
    resetForm();
    window.scrollTo({ top: 0, behavior: 'smooth' });
  });
  saveBtn?.addEventListener('click', () => {
    try {
      const result = computeResult();
      saveResult(result);
    } catch (error) {
      console.error(ERROR_CODES.STORAGE, error);
    }
  });
}

// --- Initialisation ---
renderQuestions();
renderHistory();
bindEvents();
updateProgress();
