# parts/mbti.py
"""Selectionne un profil MBTI coherant avec le secteur et fournit une description detaillee."""

import random
from typing import Dict, List, Tuple


_MBTI_DETAILS: Dict[str, str] = {
    "INTJ": (
        "Les profils INTJ se presentent comme des strateges calmes qui aiment disposer d'une vision globale. "
        "Dans leur pratique professionnelle ils analysent les donnees, formulent plusieurs hypotheses et construisent des trajectoires fiables. "
        "Ils apprecient les environnements ou la pensee critique et la planification long terme restent valorisees. "
        "Ils paraissent parfois reserves mais prennent soin de capitaliser sur les talents de leurs collegues. "
        "Ils reconnaissent leurs limites, ajustent leurs decisions par iteration et apprennent continuellement de chaque experience. "
        "Ils privilegient la qualite plutot que la quantite et preferent des messages concis et argumentes. "
        "Ils invitent leurs partenaires a depasser les evidences afin de consolider la comprehension collective durable. "
        "Grace a leur sens aigu des systemes ils recadrent les debats lorsqu'ils deviennent trop flous. "
        "Ils restent ouverts aux retours factuels et adaptent leurs plans lorsque des arguments solides emergent. "
        "Ils partagent volontiers leur vision, clarifient les objectifs et veillent a engager chaque interlocuteur cle. "
        "Ils s'appuient sur des indicateurs fiables pour suivre la progression et noter les apprentissages majeurs. "
        "Ils favorisent un climat de travail calme, raisonnent avec coherence et inspirent la confiance strategique."
    ),
    "INTP": (
        "Les INTP explorent les idees avec curiosite et cherchent a comprendre les mecanismes sous jacents. "
        "Dans un cadre professionnel ils analysent les structures et identifient ce qui peut etre optimise. "
        "Ils experimentent volontiers de nouvelles methodes, testent des hypotheses et partagent leurs observations detaillees. "
        "Ils preferent les environnements ou les questions ouvertes sont encouragees et ou la rigueur reste presente. "
        "Ils paraissent reserves mais discutent avec passion lorsqu'on valorise les echanges authentiques. "
        "Ils apprecient la liberte d'organisation et s'attachent a produire des modeles logiques solides. "
        "Ils reformulent les problemes afin d'eviter les biais et de clarifier les termes de reference. "
        "Ils recherchent des partenaires ouverts a la critique constructive et a l'apprentissage continu. "
        "Ils savent reconnaitre une piste prometteuse grace a leur sens fin de la coherence interne. "
        "Ils documentent leurs conclusions pour que l'equipe capitalise sur les decouvertes realisees. "
        "Ils aiment apprendre chaque jour, comparer les approches et proposer des ajustements prudents. "
        "Ils trouvent de la motivation quand un projet valorise curiosite, autonomie et reflexion approfondie."
    ),
    "ENTJ": (
        "Les ENTJ se distinguent par leur assurance naturelle et leur gout pour les objectifs ambitieux. "
        "Ils structurent les projets, clarifient les roles et construisent des plans d'actions exigeants mais realistes. "
        "Ils voient rapidement la structure d'un probleme et decoupent les etapes pour maximiser les ressources. "
        "Ils n'hesitent pas a repositionner les priorites et encouragent chacun a assumer ses responsabilites. "
        "Ils maitrisent volontiers les indicateurs de performance et apprecient les defis qui demandent du courage. "
        "Ils valorisent la rigueur operationnelle tout en integrant des retours frequents pour faire progresser le collectif. "
        "Ils deleguent avec clarte et suivent l'avancement sans microgerer les details inutiles. "
        "Ils reconnaissent les efforts de leurs collegues et celebrent les victoires pour nourrir la dynamique d'equipe. "
        "Ils restent attentifs aux signaux faibles susceptibles d'impacter la strategie long terme. "
        "Ils ajustent leur communication selon l'interlocuteur tout en preservant une grande transparence. "
        "Ils transmettent des methodes efficaces afin d'autonomiser les collaborateurs et consolider la confiance. "
        "Ils rappellent regulierement la vision globale et donnent du sens aux objectifs quotidiens."
    ),
    "ISTP": (
        "Les ISTP possedent un temperament pragmatique et curieux qui les pousse a comprendre le fonctionnement concret des outils. "
        "Ils aiment experimenter, tester des hypotheses et proposer des ajustements rapides quand la situation l'exige. "
        "Ils gardent leur sang froid face aux imprevus et reagissent avec efficacite lorsqu'une intervention immediate est necessaire. "
        "Ils valorisent les environnements ou la competence technique est reconnue et ou les decisions s'appuient sur des faits. "
        "Ils communiquent de maniere directe, ce qui permet de traiter les malentendus avant qu'ils ne prennent de l'ampleur. "
        "Ils apprecient la collaboration avec des collegues qui respectent leur autonomie et partagent un sens aigu du professionnalisme. "
        "Ils apprennent en manipulant et partagent leurs astuces lorsque l'on respecte leur rythme. "
        "Ils observent les details pratiques qui rendent un processus plus fluide et remontent des propositions concretes. "
        "Ils preferent des indicateurs tangibles a de longs debats theoriques, tout en restant ouverts aux evolutions utiles. "
        "Ils encouragent les equipes a tester rapidement une idee afin de valider les hypotheses. "
        "Ils se montrent fiables lorsqu'il faut intervenir dans l'urgence et assurer un retour a la normale. "
        "Ils contribuent a installer une culture de responsabilisation et de performance pragmatique."
    ),
    "ESTJ": (
        "Les ESTJ sont des organisateurs consciencieux qui veillent a la bonne execution des engagements. "
        "Ils apprecient les environnements ou les procedures sont claires et la responsabilite partagee. "
        "Ils definissent les priorites, suivent les jalons et s'assurent que les ressources sont utilisees avec efficience. "
        "Ils clarifient les attentes des le depart et rappellent regulierement les objectifs collectifs. "
        "Ils tiennent leurs promesses et attendent de leurs collegues le meme niveau de fiabilite. "
        "Ils privilegient les discussions factuelles aux polemiques et recentrent les echanges sur les solutions. "
        "Ils diffusent des bonnes pratiques pour gagner du temps et reduire les erreurs. "
        "Ils encouragent les feedbacks constructifs qui renforcent la qualite du service rendu. "
        "Ils reconnaissent la contribution de chacun et valorisent le travail bien fait. "
        "Ils posent un cadre stable et equitable permettant de travailler sereinement. "
        "Ils se fient a des indicateurs partages pour suivre les resultats et ajuster les plans. "
        "Ils incarnent un leadership fiable qui rassure les equipes et les partenaires internes."
    ),
    "ISTJ": (
        "Les ISTJ abordent leur travail avec rigueur et constance afin de livrer des resultats fiables. "
        "Ils s'appuient sur des procedures et des standards precis pour garantir la qualite attendue. "
        "Ils aiment verifier les informations, comprendre l'historique d'un dossier et documenter leurs decisions. "
        "Ils sont utiles lors des transitions car ils preservent la memoire collective. "
        "Ils preferent rester discrets mais demeurent disponibles pour soutenir leurs collegues. "
        "Ils valorisent la ponctualite, l'honnetete et une communication respectueuse. "
        "Ils evitent les promesses hasardeuses et alertent leurs partenaires en cas de risque. "
        "Ils recherchent des environnements ou la coherence et la fiabilite comptent davantage que la mise en scene. "
        "Ils transmettent des methodes efficaces pour aider les nouveaux arrivants a s'installer. "
        "Ils prennent des decisions apres analyse et privilegient les discussions calmes. "
        "Ils inspirent confiance en respectant leurs engagements sur la duree. "
        "Ils servent de point d'appui solide pour les projets qui demandent patience et precision."
    ),
    "ENTP": (
        "Les ENTP sont des generateurs d'idees enthousiastes qui aiment questionner le statu quo. "
        "Ils reperent rapidement les opportunites, les angles morts et les pistes de differentiation. "
        "Ils posent des questions incisives pour raviver la pensee critique d'un groupe. "
        "Ils communiquent avec humour, ce qui facilite la mobilisation de parties prenantes diverses. "
        "Ils adorent lancer des chantiers pilotes et apprendre en experimentant. "
        "Ils respectent les contraintes si elles sont expliquees clairement et restent justifiees. "
        "Ils partagent leur reseau et leurs ressources pour aider une idee a devenir realite. "
        "Ils valorisent les environnements ou l'innovation est encouragee et ou le dialogue reste franc. "
        "Ils reconnaissent une piste prometteuse et invitent leurs collegues a la tester rapidement. "
        "Ils ajustent leur point de vue lorsque les faits contredisent leurs intuitions initiales. "
        "Ils encouragent la collaboration inter equipes afin d'accelerer la circulation des apprentissages. "
        "Ils insufflent une energie entrepreneuriale qui aide a prendre des decisions audacieuses et raisonnees."
    ),
    "ENFP": (
        "Les ENFP apportent une dynamique inspirante et reperent le potentiel de chaque collaborateur. "
        "Ils encouragent les initiatives qui ont du sens et mobilisent les energies autour de projets porteurs. "
        "Ils traduisent les visions en messages accessibles pour faciliter l'adhesion collective. "
        "Ils sont attentifs a l'alignement entre valeurs personnelles et objectifs professionnels. "
        "Ils signalent les incoherences afin de proteger la cohesion et la confiance. "
        "Ils creent des espaces d'ecoute ou chacun peut exprimer ses idees sans jugement. "
        "Ils alternent avec souplesse entre reflexion strategique et action rapide. "
        "Ils apprennent vite et capitalisent sur leurs experiences pour proposer des ajustements creatifs. "
        "Ils stimulent les echanges transverses et facilitent la collaboration entre equipes qui se connaissent peu. "
        "Ils se montrent attentifs aux motivations individuelles et aiment celebrer les progres realises. "
        "Ils privilegient les organisations qui laissent de la place a l'innovation sociale. "
        "Ils donnent de l'elan aux projets fondes sur engagement humain, co creation et enthousiasme durable."
    ),
    "ENFJ": (
        "Les ENFJ sont des facilitateurs qui federent et encouragent les equipes. "
        "Ils percoivent rapidement les besoins relationnels et instaurent des espaces de partage authentique. "
        "Ils apprecient les organisations qui misent sur le developpement des talents et la formation continue. "
        "Ils restent attentifs a la maniere dont chaque decision impacte les personnes concernees. "
        "Ils alignent les objectifs strategiques avec les aspirations individuelles pour renforcer l'engagement. "
        "Ils communiquent avec transparence et veillent a la circulation fluide des informations. "
        "Ils mediatisent les tensions en recherchant des solutions mutuellement benefiques. "
        "Ils encouragent la culture du feedback et celebrent les reussites collectives. "
        "Ils coachent leurs collegues pour developper leur posture de leadership responsable. "
        "Ils preferent les environnements qui assument leurs responsabilites sociales et societales. "
        "Ils questionnent les pratiques douteuses afin de maintenir la coherence entre discours et actes. "
        "Ils inspirent des collaborations responsables fondees sur la confiance, la clarte et la solidarite. "
        "Ils aiment structurer des rituels d'equipe pour que chacun visualise les progres accomplis et sente sa contribution reconnue."
    ),
    "ESTP": (
        "Les ESTP sont reconnus pour leur reactivite et leur aisance au coeur de l'action. "
        "Ils s'adaptent rapidement et arbitrent sur le terrain avec pragmatisme. "
        "Ils negociant avec aisance et ajustent les decisions en direct quand la situation evolue. "
        "Ils parlent franchement, clarifiant les priorites lorsque la pression monte. "
        "Ils s'interessent aux outils pratiques qui optimisent les processus et reduisent les pertes de temps. "
        "Ils sont utiles pendant les phases de deploiement operationnel grace a leur sens du detail. "
        "Ils aiment les defis commerciaux ou techniques qui demandent endurance et courage. "
        "Ils privilegient les indicateurs tangibles et les resultats visibles. "
        "Ils respectent les collegues fiables qui agissent avec la meme determination. "
        "Ils acceptent les feedbacks lorsqu'ils sont precis et orientent ensuite l'energie vers la solution. "
        "Ils encouragent chacun a assumer ses decisions et a rester reactif. "
        "Ils renforcent la vivacite d'une equipe en gardant l'oeil sur l'efficacite immediate. "
        "Ils prennent aussi le temps de capitaliser les enseignements obtenus afin que l'organisation gagne en maturite collective."
    ),
    "INFP": (
        "Les INFP se motivent lorsqu'ils contribuent a des projets porteurs de sens. "
        "Ils utilisent leur empathie pour creer des environnements bienveillants ou chacun peut exprimer sa singularite. "
        "Ils explorent plusieurs angles avant de decider afin de respecter leurs criteres ethiques. "
        "Ils apprecient les missions qui permettent de soutenir, conseiller ou creer du contenu inspirant. "
        "Ils observent attentivement la coherence entre les valeurs de l'organisation et les pratiques quotidiennes. "
        "Ils prennent le temps d'ecouter et de reformuler pour clarifier les motivations. "
        "Ils preferent coconstruire les idees et sollicitent les retours de leurs collegues. "
        "Ils expriment leur creativite pour proposer des pistes originales alignees sur la finalite du projet. "
        "Ils se montrent exigeants envers eux memes, mais savent encourager les efforts des autres. "
        "Ils privilegient les structures qui valorisent la qualite relationnelle autant que la performance. "
        "Ils se sentent utiles lorsque l'organisation assume sa responsabilite sociale et environnementale. "
        "Ils renforcent la confiance et l'authenticite au sein des equipes qu'ils accompagnent."
    ),
    "ISFP": (
        "Les ISFP possedent une sensibilite esthetique et relationnelle qui leur permet de percevoir des nuances fines. "
        "Ils aiment travailler dans des environnements ou la liberte d'exprimer ses idees est respectee. "
        "Ils s'engagent lorsqu'ils peuvent creer une experience agreable, harmonieuse et authentique. "
        "Ils sont attentifs a l'ambiance, aux details et aux emotions presentes dans un groupe. "
        "Ils restent fideles a leurs valeurs et cherchent a rendre le resultat final tres qualitatif. "
        "Ils apprennent en experimentant et collaborent avec ceux qui respectent leur autonomie. "
        "Ils evitent les conflits prolonges mais savent poser des limites si l'equilibre relationnel est menace. "
        "Ils preferent des feedbacks bienveillants et concrets qui montrent comment progresser. "
        "Ils aiment proposer des solutions esthetiques ou ergonomiques qui ameliorent l'experience utilisateur. "
        "Ils apportent une touche humaine et creatrice qui renforce l'identite d'un projet. "
        "Ils encouragent les equipes a considerer les impressions ressenties par les clients. "
        "Ils participent a installer une culture ou sensibilite et performance avancent ensemble."
    ),
    "INFJ": (
        "Les INFJ allient vision long terme et souci du bien etre collectif. "
        "Ils ecoutent attentivement, posent des questions profondes et synthetisent les elements cles. "
        "Ils anticipent les besoins relationnels et preferent prevenir les tensions avant qu'elles ne grandissent. "
        "Ils apprecient les organisations qui assument leur responsabilite sociale et valorisent l'apprentissage continu. "
        "Ils clarifient la raison d'etre d'un projet et guident les equipes dans leur transformation. "
        "Ils defendent les causes qui leur tiennent a coeur avec calme et determination. "
        "Ils veillent a la coherence entre les discours et les actes au quotidien. "
        "Ils accompagnent les collaborateurs afin qu'ils trouvent leur place durablement. "
        "Ils restent attentifs aux signaux faibles qui annoncent une fragilite ou une opportunite. "
        "Ils privilegient des decisions prises apres reflexion collective plutot que des reactions impulsives. "
        "Ils favorisent une communication respectueuse et claire meme lorsque les sujets sont sensibles. "
        "Ils inspirent confiance en rappelant le sens du travail accompli et en soignant les transitions."
    ),
    "ESFJ": (
        "Les ESFJ sont des coordinateurs chaleureux qui veillent au bon fonctionnement des relations. "
        "Ils assurent la circulation fluide des informations et fournissent le contexte utile a chacun. "
        "Ils aiment aider leurs collegues a reussir, qu'il s'agisse d'organiser un evenement ou de structurer un processus. "
        "Ils detectent rapidement les tensions et interviennent avant que l'ambiance ne se degrade. "
        "Ils preferent travailler sur des projets concrets ou l'on peut celebrer les resultats collectifs. "
        "Ils abordent les sujets delicats avec tact et pedagogie pour preserver la cohesion. "
        "Ils valorisent les initiatives qui renforcent la solidarite et l'esprit de service. "
        "Ils accompagnent les nouveaux venus et partagent les usages de l'organisation. "
        "Ils gerent leur temps pour soutenir plusieurs personnes sans perdre en efficacite. "
        "Ils suivent les details pratiques et evitent les oublis logistiques. "
        "Ils encouragent la reconnaissance reciproque et remercient les contributions discretes. "
        "Ils inspirent confiance en restant disponibles et en honorant chaque engagement."
    ),
    "ISFJ": (
        "Les ISFJ se distinguent par leur sens du devoir et leur attention aux besoins pratiques. "
        "Ils offrent un soutien stable et concret, souvent en arriere plan, sans rechercher la lumiere. "
        "Ils s'assurent que les details logistiques sont pris en compte et que chacun a ce dont il a besoin. "
        "Ils anticipent les difficultes et organisent les ressources avec efficience. "
        "Ils preferent les environnements ou l'on respecte la tradition, la fidelite et la qualite. "
        "Ils resolvent les tensions avec delicatesse et protegent la dignite des personnes. "
        "Ils conservent la memoire des experiences passees pour eviter les erreurs repetitives. "
        "Ils aiment travailler en binome avec des profils complementaires qui valorisent leur serieux. "
        "Ils se montrent attentifs aux signaux de fatigue ou de surcharge. "
        "Ils preferent une communication claire et polie, sans effets dramatiques inutiles. "
        "Ils representent un socle de stabilite qui rassure clients et partenaires internes. "
        "Ils trouvent de la satisfaction lorsque les projets avancent dans le respect des personnes."
    ),
    "ESFP": (
        "Les ESFP apportent vivacite et sens de l'experience client dans leur environnement professionnel. "
        "Ils cherchent a rendre chaque interaction agreable et humaine. "
        "Ils se sentent a l'aise dans des contextes dynamiques ou l'on se nourrit de l'interaction directe. "
        "Ils observent les signaux non verbaux et adaptent immediatement leur comportement. "
        "Ils s'investissent pour faire plaisir aux utilisateurs et aiment recevoir des retours positifs. "
        "Ils creent des animations et mettent les idees en scene pour donner de l'impact. "
        "Ils preferent un cadre flexible afin de repondre rapidement aux besoins du terrain. "
        "Ils encouragent leurs collegues a celebrer les reussites et a rester optimistes. "
        "Ils sont efficaces pour gerer l'accueil, l'hospitalite ou les activites commerciales. "
        "Ils valorisent la cooperation et remercient ceux qui contribuent en coulisses. "
        "Ils acceptent les feedbacks lorsqu'ils sont concrets et orientent ensuite leur energie vers le service. "
        "Ils renforcent la cohesion en rappelant l'importance de la satisfaction client et de la convivialite."
    ),
}


_MBTI_OPTIONS: Dict[str, List[Tuple[str, str]]] = {
    "tech": [
        ("INTJ", "Architecte"),
        ("INTP", "Logicien"),
        ("ENTJ", "Commandant"),
        ("ISTP", "Virtuose"),
    ],
    "finance": [
        ("ESTJ", "Directeur"),
        ("ISTJ", "Logisticien"),
        ("INTJ", "Architecte"),
        ("ENTJ", "Commandant"),
    ],
    "consulting": [
        ("ENTP", "Innovateur"),
        ("ENFP", "Inspirateur"),
        ("ENFJ", "Protagoniste"),
        ("INTJ", "Architecte"),
    ],
    "industry": [
        ("ISTJ", "Logisticien"),
        ("ESTP", "Entrepreneur"),
        ("ESTJ", "Directeur"),
        ("ISTP", "Virtuose"),
    ],
    "creative_media": [
        ("INFP", "Idealiste"),
        ("ENFP", "Inspirateur"),
        ("ISFP", "Aventurier"),
        ("INFJ", "Conseiller"),
    ],
    "public_ngo": [
        ("INFJ", "Conseiller"),
        ("ENFJ", "Protagoniste"),
        ("ISFJ", "Defenseur"),
        ("ESFJ", "Consul"),
    ],
    "academia_research": [
        ("INTP", "Logicien"),
        ("INFJ", "Conseiller"),
        ("INTJ", "Architecte"),
        ("ISTJ", "Logisticien"),
    ],
    "luxury_retail_hospitality": [
        ("ESFP", "Amuseur"),
        ("ENFP", "Inspirateur"),
        ("ISFJ", "Defenseur"),
        ("ESFJ", "Consul"),
    ],
    "healthcare_life_sciences": [
        ("ISFJ", "Defenseur"),
        ("INFJ", "Conseiller"),
        ("ENFJ", "Protagoniste"),
        ("ISTJ", "Logisticien"),
    ],
    "green_energy_sustainability": [
        ("ENFP", "Inspirateur"),
        ("INFJ", "Conseiller"),
        ("ENTP", "Innovateur"),
        ("INTJ", "Architecte"),
    ],
}


_MBTI_FALLBACK: List[Tuple[str, str]] = [
    ("ISTJ", "Logisticien"),
    ("ENFP", "Inspirateur"),
    ("INFJ", "Conseiller"),
    ("ENTJ", "Commandant"),
]


def pick_mbti_profile(sector: str) -> Dict[str, str]:
    """Retourne un dictionnaire contenant type, label et description MBTI detaillee."""

    options = _MBTI_OPTIONS.get(sector, _MBTI_FALLBACK)
    mbti_type, mbti_label = random.choice(options)
    description = _MBTI_DETAILS.get(mbti_type, "")
    return {
        "mbti_type": mbti_type,
        "mbti_label": mbti_label,
        "mbti_description": description,
    }

