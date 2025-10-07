/* Pathfinder Test App — no external deps */
(function(){
  'use strict';

  // i18n (FR only for now)
  const T = {
    start: 'Commencer', next: 'Suivant', prev: 'Précédent', submit: 'Terminer',
    scaleLabels: ['1', '2', '3', '4', '5'],
  };

  // Questions (20 items), axes: EI / SN / TF / JP, dir: +1/-1
  const QUESTIONS = [
    { axis:'EI', dir:+1, text:"Je me sens porté·e par les échanges en groupe." },
    { axis:'EI', dir:-1, text:"Je préfère réfléchir seul·e avant de partager." },
    { axis:'EI', dir:+1, text:"Je m'exprime facilement à l'oral devant la classe." },
    { axis:'EI', dir:-1, text:"Je clarifie mes idées par l'écrit avant tout." },
    { axis:'SN', dir:+1, text:"Je m'appuie sur des faits concrets pour décider." },
    { axis:'SN', dir:-1, text:"J'aime explorer des possibilités futures et des symboles." },
    { axis:'SN', dir:+1, text:"Je suis à l'aise avec les plans détaillés étape par étape." },
    { axis:'SN', dir:-1, text:"J'imagine vite des scénarios alternatifs pour avancer." },
    { axis:'TF', dir:+1, text:"Je privilégie la logique même si c'est exigeant." },
    { axis:'TF', dir:-1, text:"Je protège l'harmonie quand je donne un avis." },
    { axis:'TF', dir:+1, text:"Je compare les options via des critères mesurables." },
    { axis:'TF', dir:-1, text:"J'intègre l'expérience des personnes dans mes choix." },
    { axis:'JP', dir:+1, text:"Je structure mes objectifs et j'aime les jalons." },
    { axis:'JP', dir:-1, text:"Je laisse une place aux opportunités de dernière minute." },
    { axis:'JP', dir:+1, text:"Décider vite me rassure et clarifie les choses." },
    { axis:'JP', dir:-1, text:"Je préfère garder plusieurs options ouvertes." },
    { axis:'EI', dir:+1, text:"Je me ressource avec d'autres (clubs, asso, etc.)." },
    { axis:'SN', dir:-1, text:"Je vois vite le sens caché derrière un sujet." },
    { axis:'TF', dir:+1, text:"Je sépare facilement faits et opinions." },
    { axis:'JP', dir:-1, text:"J'aime improviser quand le plan change." },
  ];

  const STORAGE_KEY = 'pf_test_state_v1';

  // Pure logic — exported for tests
  function computeAxes(answers){
    const scores = { EI:0, SN:0, TF:0, JP:0 };
    QUESTIONS.forEach((q, i)=>{
      const v = Number(answers[i] || 0);
      const centered = v - 3; // 1..5 -> -2..+2
      scores[q.axis] += centered * q.dir;
    });
    return scores;
  }
  function computeType(scores){
    const letters = [
      scores.EI >= 0 ? 'E':'I',
      scores.SN >= 0 ? 'S':'N',
      scores.TF >= 0 ? 'T':'F',
      scores.JP >= 0 ? 'J':'P',
    ];
    return letters.join('');
  }
  function paginate(items, perPage){
    const pages = [];
    for(let i=0;i<items.length;i+=perPage) pages.push(items.slice(i,i+perPage));
    return pages;
  }

  // API stubs (set USE_API_STUBS=true by default)
  const USE_API_STUBS = true;
  async function apiSubmitTest(payload){
    if(USE_API_STUBS){
      const scores = computeAxes(payload.answers);
      return { ok:true, type: computeType(scores), axes: scores };
    }
    const r = await fetch('/api/test/submit',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(payload)});
    return r.json();
  }
  async function apiRunAnalysis(payload){
    if(USE_API_STUBS){
      return { ok:true, recommended:[{title:'Data Analyst Junior', industry:'Tech', score:0.72},{title:'Assistant Community Manager', industry:'Marketing', score:0.61}] };
    }
    const r = await fetch('/api/analysis/run',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(payload)});
    return r.json();
  }

  // UI wiring
  function $(sel){ return document.querySelector(sel); }
  function el(tag, attrs={}, children=[]){ const e=document.createElement(tag); Object.entries(attrs).forEach(([k,v])=>{ if(k==='class') e.className=v; else if(k==='for') e.htmlFor=v; else e.setAttribute(k,v); }); children.forEach(c=>{ if(typeof c==='string') e.appendChild(document.createTextNode(c)); else e.appendChild(c);}); return e; }

  const perPage = 5; // questions per page
  const PAGES = paginate(QUESTIONS, perPage);
  let currentPage = 0; // currentPage (int): page index 0..n-1; utilisé par navigation
  let answers = loadState() || {};

  function renderPage(idx){
    const wrap = $('#pageWrap');
    wrap.innerHTML = '';
    const pageQs = PAGES[idx];
    pageQs.forEach((q, i)=>{
      const gIdx = idx*perPage + i; // global index
      const qId = `q${gIdx}`;
      const field = el('fieldset',{class:'question'});
      field.appendChild(el('legend',{class:'sr-only'},[`${gIdx+1}`]));
      field.appendChild(el('h3',{},[`${gIdx+1}. ${q.text}`]));
      const scale = el('div',{class:'likert', role:'radiogroup','aria-labelledby':`${qId}-label`});
      T.scaleLabels.forEach((lab, valIdx)=>{
        const val = valIdx+1;
        const id = `${qId}_${val}`;
        const label = el('label',{},[
          el('input',{type:'radio', name:qId, id, value:String(val), 'aria-label':lab}),
          el('span',{},[lab])
        ]);
        if(Number(answers[gIdx])===val){ label.querySelector('input').checked = true; }
        scale.appendChild(label);
      });
      field.appendChild(scale);
      wrap.appendChild(field);
    });
    $('#btnPrev').disabled = (idx===0);
    $('#btnNext').textContent = (idx===PAGES.length-1) ? T.submit : T.next;
    updateProgress();
  }

  function updateProgress(){
    const answered = Object.keys(answers).filter(k=>answers[k]).length;
    const pct = Math.round(answered / QUESTIONS.length * 100);
    $('#bar').style.width = pct + '%';
    $('#pct').textContent = pct + '%';
  }

  function saveState(){ localStorage.setItem(STORAGE_KEY, JSON.stringify(answers)); }
  function loadState(){ try{ return JSON.parse(localStorage.getItem(STORAGE_KEY)||'{}'); } catch(e){ return {}; } }

  function handleNext(){
    // Read current page answers
    const pageQs = PAGES[currentPage];
    for(let i=0;i<pageQs.length;i++){
      const gIdx = currentPage*perPage + i;
      const val = (document.querySelector(`input[name="q${gIdx}"]:checked`)||{}).value;
      if(!val){
        alert('Merci de répondre à toutes les questions de cette page.');
        return;
      }
      answers[gIdx] = Number(val);
    }
    saveState();
    if(currentPage < PAGES.length-1){
      currentPage += 1;
      renderPage(currentPage);
      window.scrollTo({top:0, behavior:'smooth'});
    } else {
      // Submit
      onSubmit();
    }
  }
  function handlePrev(){
    if(currentPage>0){ currentPage -= 1; renderPage(currentPage); window.scrollTo({top:0,behavior:'smooth'}); }
  }

  function openResultModal() {
    const modal = $('#result');
    modal.classList.remove('hidden');
    // Focus trap simple
    const focusables = modal.querySelectorAll('a[href],button');
    const first = focusables[0], last = focusables[focusables.length-1];
    function trap(e){ if(e.key==='Tab'){ if(e.shiftKey && document.activeElement===first){ e.preventDefault(); last.focus(); } else if(!e.shiftKey && document.activeElement===last){ e.preventDefault(); first.focus(); } } }
    modal.addEventListener('keydown', trap);
    first && first.focus();
  }
  function closeResultModal(){ $('#result').classList.add('hidden'); $('#btnStart').focus(); }

  async function onSubmit(){
    const orderedAnswers = Array.from({length:QUESTIONS.length}, (_,i)=>answers[i]||0);
    const payload = { answers: orderedAnswers };
    const res = await apiSubmitTest(payload);
    const scores = res.axes, type = res.type;
    $('#typeLine').textContent = `${type} — Profil Pathfinder`;
    renderAxes(scores);
    $('#advice').textContent = adviceFor(type);
    // tracking stub
    console.info('track:event', { name:'test_completed', type, scores });
    openResultModal();
  }

  function renderAxes(scores){
    const wrap = $('#axes'); wrap.innerHTML='';
    const rows=[['I','E','EI'],['N','S','SN'],['F','T','TF'],['P','J','JP']];
    rows.forEach(([lLabel, rLabel, key])=>{
      const total=8; const s = Math.max(-total, Math.min(total, scores[key]||0));
      const pct = Math.round((s + total) / (2*total) * 100);
      const row = el('div',{class:'row'},[
        el('span',{},[lLabel]),
        el('div',{class:'progress'},[ el('div',{style:`width:${pct}%`},[]) ]),
        el('span',{},[rLabel])
      ]);
      wrap.appendChild(row);
    });
  }

  function adviceFor(type){
    // Simple, original, generic copy
    const base = {
      E:"Tu gagnes de l’énergie avec les autres : mise sur les projets en équipe et les formats oraux.",
      I:"Tu avances bien en solo concentré·e : donne-toi du temps calme pour réfléchir avant de partager.",
      S:"Tu préfères le concret et les faits : élabore des plans détaillés pour sécuriser la progression.",
      N:"Tu vois vite les possibilités : liste tes idées puis sélectionne celles qui sont actionnables.",
      T:"Tu tranches via des critères logiques : rappelle-les dans tes échanges pour plus de clarté.",
      F:"Tu valorises l’impact humain : précise tes attentes relationnelles pour garder une bonne dynamique.",
      J:"Tu aimes structurer : définis des jalons et des échéances réalistes.",
      P:"Tu restes flexible : prévois des alternatives et garde une marge pour improviser."
    };
    const lines = [ base[type[0]], base[type[1]], base[type[2]], base[type[3]] ].filter(Boolean);
    return lines.join(' ');
  }

  async function onRunAnalysis(){
    const orderedAnswers = Array.from({length:QUESTIONS.length}, (_,i)=>answers[i]||0);
    const scores = computeAxes(orderedAnswers);
    const payload = { mbti_axes: {EI: Math.sign(scores.EI), SN: Math.sign(scores.SN), TF: Math.sign(scores.TF), JP: Math.sign(scores.JP)}, interests: [], skills_self: {}, constraints: {} };
    const res = await apiRunAnalysis(payload);
    alert('Parcours (exemple):\n' + res.recommended.map(x=>`• ${x.title} — ${x.industry} (${Math.round(x.score*100)}%)`).join('\n'));
  }

  function startQuiz(){
    $('#quiz').classList.remove('hidden');
    renderPage(currentPage);
  }

  // Wire events when DOM ready
  document.addEventListener('DOMContentLoaded', ()=>{
    $('#btnStart')?.addEventListener('click', startQuiz);
    $('#btnNext')?.addEventListener('click', handleNext);
    $('#btnPrev')?.addEventListener('click', handlePrev);
    $('#btnCloseResult')?.addEventListener('click', closeResultModal);
    $('#btnRunAnalysis')?.addEventListener('click', onRunAnalysis);

    // Restore saved state answers into current page
    if(Object.keys(answers).length){ startQuiz(); }
  });

  // Exports for unit tests
  if (typeof module !== 'undefined') {
    module.exports = { computeAxes, computeType, paginate, QUESTIONS };
  }
})();

