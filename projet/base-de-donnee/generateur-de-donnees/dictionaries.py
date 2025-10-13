# dictionaries.py
# ==========================================================
# Contient exclusivement les dictionnaires de référence.
# ==========================================================

industries_reference = {
    "tech": {
        "label": "Technology & IT",
        "aliases": ["tech", "information technology", "digital", "IT"],
        "description": "Software development, cloud computing, cybersecurity, data science, and digital infrastructure."
    },
    "finance": {
        "label": "Finance & Banking",
        "aliases": ["finance", "banking", "financial services", "investment"],
        "description": "Banking, investment, insurance, risk management, and accounting."
    },
    "consulting": {
        "label": "Consulting & Advisory",
        "aliases": ["consulting", "advisory", "management consulting", "strategy"],
        "description": "Strategy, management, IT, risk, and operations consulting."
    },
    "industry": {
        "label": "Industry & Engineering",
        "aliases": ["industry", "manufacturing", "engineering", "supply chain"],
        "description": "Manufacturing, supply chain, quality assurance, energy, transport, and heavy industry."
    },
    "creative_media": {
        "label": "Creative Industries & Media",
        "aliases": ["creative", "media", "design", "arts", "entertainment"],
        "description": "Design, advertising, video games, film, publishing, and digital media."
    },
    "public_ngo": {
        "label": "Public Sector & NGOs",
        "aliases": ["public", "ngo", "non-profit", "humanitarian", "government"],
        "description": "Non-profit organizations, international institutions, humanitarian aid, and public administration."
    },
    "academia_research": {
        "label": "Academia & Research",
        "aliases": ["academia", "research", "education", "university"],
        "description": "Universities, laboratories, think tanks, and scientific research institutions."
    },
    "luxury_retail_hospitality": {
        "label": "Luxury, Retail & Hospitality",
        "aliases": ["luxury", "retail", "hospitality", "tourism", "fashion"],
        "description": "Luxury brands, hotels, restaurants, travel, retail, and customer experience."
    }
}

FIRST_NAMES = [
    "Thomas","Lucas","Hugo","Enzo","Louis","Nathan","Jules","Ethan","Maxime","Paul",
    "Clément","Antoine","Alexandre","Mathis","Gabriel","Arthur","Nicolas","Matthieu","Adrien","Noah",
    "Léo","Baptiste","Romain","Kylian","Florian","Damien","Vincent","Quentin","Yanis","Théo",
    "David","Guillaume","Samuel","Benjamin","Kevin","Simon","Julien","Raphaël","Olivier","Charles",
    "Camille","Élise","Juliette","Sophie","Léa","Manon","Chloé","Camille","Lucie","Emma",
    "Sarah","Clara","Mathilde","Anaïs","Pauline","Marion","Laura","Charlotte","Émilie","Justine",
    "Lisa","Margaux","Cécile","Mélanie","Aurélie","Amandine","Elodie","Marine","Caroline","Inès",
    "Eva","Agathe","Julie","Salomé","Amélie","Maëlle","Alice","Nina","Océane","Ambre",
    "Victoria","Valentine","Louise","Noémie","Adèle","Morgane","Estelle","Hélène","Sandra","Sabrina",
    "Gwenaëlle","Coralie","Laurine","Maeva","Mélissa","Tiffany","Clémentine","Isabelle","Fanny","Nathalie"

]

LAST_NAMES = [
    "Durand","Lefevre","Morel","Fournier","Lambert","Fontaine","Chevalier","Garnier","Rousseau","Francois",
    "Lopez","Perrin","Renaud","Blanchard","Collet","Barbier","Renard","Marchand","Pichon","Jacquet",
    "Benoit","Grondin","Guillon","Charpentier","Julien","Paris","Lucas","Baron","Perrot","Dumont",
    "Guichard","Carpentier","Brun","Maillard","Adam","Noel","Descamps","Royer","Dupuy","Marty",
    "Gaillard","Monet","Pelletier","Hoarau","Boucher","Cordier","Rodriguez","Bouvier","Laporte","Texier",
    "Guillaume","Jourdan","Gros","Caron","Rolland","Weber","Albert","Delmas","Maury","Lemaitre",
    "Bertin","Germain","Langlois","Poulain","Vallee","Rault","Journet","Vidal","Roger","Arnaud",
    "Collin","Millet","Leclercq","Barre","Philippe","Prevost","Loiseau","Lebrun","Hebert","Roger",
    "Simon","Leconte","Georges","Andre","Chartier","Bigot","Voisin","Delaunay","Daniel","Raynaud",
    "Brunet","Charrier","Lagarde","Poullet","Bertrand","Fernandez","Morin","Dupont","Petit","Martin"

]

cities_fr = {
    "Paris": {"departement": "Paris", "region": "Île-de-France", "weight": 0.2037},
    "Marseille": {"departement": "Bouches-du-Rhône", "region": "Provence-Alpes-Côte d’Azur", "weight": 0.0713},
    "Lyon": {"departement": "Rhône", "region": "Auvergne-Rhône-Alpes", "weight": 0.0611},
    "Toulouse": {"departement": "Haute-Garonne", "region": "Occitanie", "weight": 0.0509},
    "Nice": {"departement": "Alpes-Maritimes", "region": "Provence-Alpes-Côte d’Azur", "weight": 0.0407},
    "Nantes": {"departement": "Loire-Atlantique", "region": "Pays de la Loire", "weight": 0.0356},
    "Montpellier": {"departement": "Hérault", "region": "Occitanie", "weight": 0.0336},
    "Strasbourg": {"departement": "Bas-Rhin", "region": "Grand Est", "weight": 0.0326},
    "Bordeaux": {"departement": "Gironde", "region": "Nouvelle-Aquitaine", "weight": 0.0326},
    "Lille": {"departement": "Nord", "region": "Hauts-de-France", "weight": 0.0305},
    "Rennes": {"departement": "Ille-et-Vilaine", "region": "Bretagne", "weight": 0.0224},
    "Reims": {"departement": "Marne", "region": "Grand Est", "weight": 0.0183},
    "Saint-Étienne": {"departement": "Loire", "region": "Auvergne-Rhône-Alpes", "weight": 0.0173},
    "Toulon": {"departement": "Var", "region": "Provence-Alpes-Côte d’Azur", "weight": 0.0173},
    "Grenoble": {"departement": "Isère", "region": "Auvergne-Rhône-Alpes", "weight": 0.0173},
    "Dijon": {"departement": "Côte-d'Or", "region": "Bourgogne-Franche-Comté", "weight": 0.0163},
    "Angers": {"departement": "Maine-et-Loire", "region": "Pays de la Loire", "weight": 0.0163},
    "Nîmes": {"departement": "Gard", "region": "Occitanie", "weight": 0.0153},
    "Villeurbanne": {"departement": "Rhône", "region": "Auvergne-Rhône-Alpes", "weight": 0.0153},
    "Clermont-Ferrand": {"departement": "Puy-de-Dôme", "region": "Auvergne-Rhône-Alpes", "weight": 0.0153},
    "Le Mans": {"departement": "Sarthe", "region": "Pays de la Loire", "weight": 0.0143},
    "Aix-en-Provence": {"departement": "Bouches-du-Rhône", "region": "Provence-Alpes-Côte d’Azur", "weight": 0.0143},
    "Brest": {"departement": "Finistère", "region": "Bretagne", "weight": 0.0143},
    "Tours": {"departement": "Indre-et-Loire", "region": "Centre-Val de Loire", "weight": 0.0132},
    "Amiens": {"departement": "Somme", "region": "Hauts-de-France", "weight": 0.0132},
    "Limoges": {"departement": "Haute-Vienne", "region": "Nouvelle-Aquitaine", "weight": 0.0122},
    "Annecy": {"departement": "Haute-Savoie", "region": "Auvergne-Rhône-Alpes", "weight": 0.0122},
    "Boulogne-Billancourt": {"departement": "Hauts-de-Seine", "region": "Île-de-France", "weight": 0.0122},
    "Perpignan": {"departement": "Pyrénées-Orientales", "region": "Occitanie", "weight": 0.0122},
    "Metz": {"departement": "Moselle", "region": "Grand Est", "weight": 0.0122},
    "Besançon": {"departement": "Doubs", "region": "Bourgogne-Franche-Comté", "weight": 0.0112},
    "Orléans": {"departement": "Loiret", "region": "Centre-Val de Loire", "weight": 0.0112},
    "Saint-Denis": {"departement": "Seine-Saint-Denis", "region": "Île-de-France", "weight": 0.0112},
    "Argenteuil": {"departement": "Val-d'Oise", "region": "Île-de-France", "weight": 0.0112},
    "Rouen": {"departement": "Seine-Maritime", "region": "Normandie", "weight": 0.0112},
    "Mulhouse": {"departement": "Haut-Rhin", "region": "Grand Est", "weight": 0.0102},
    "Caen": {"departement": "Calvados", "region": "Normandie", "weight": 0.0102},
    "Nancy": {"departement": "Meurthe-et-Moselle", "region": "Grand Est", "weight": 0.0102},
    "Avignon": {"departement": "Vaucluse", "region": "Provence-Alpes-Côte d’Azur", "weight": 0.0102},
    "Poitiers": {"departement": "Vienne", "region": "Nouvelle-Aquitaine", "weight": 0.0092}
}

intl_fr_by_country = {
    "United Kingdom": {
        "fr_pop_weight": 0.16,
        "industry_weights": {"tech":0.25,"finance":0.35,"consulting":0.15,"industry":0.02,"creative_media":0.10,"public_ngo":0.03,"academia_research":0.05,"luxury_retail_hospitality":0.05},
        "cities": {
            "London":0.40,"Manchester":0.15,"Edinburgh":0.10,"Bristol":0.08,"Birmingham":0.06,"Leeds":0.05,"Cambridge":0.05,"Oxford":0.04,"Brighton":0.04,"Glasgow":0.03
        }
    },
    "Belgium": {
        "fr_pop_weight": 0.09,
        "industry_weights": {"tech":0.10,"finance":0.10,"consulting":0.15,"industry":0.05,"creative_media":0.05,"public_ngo":0.40,"academia_research":0.10,"luxury_retail_hospitality":0.05},
        "cities": {
            "Brussels":0.40,"Antwerp":0.15,"Liege":0.10,"Ghent":0.08,"Charleroi":0.06,"Namur":0.05,"Leuven":0.05,"Mons":0.04,"Bruges":0.04,"Tournai":0.03
        }
    },
    "Switzerland": {
        "fr_pop_weight": 0.07,
        "industry_weights": {"tech":0.12,"finance":0.35,"consulting":0.12,"industry":0.06,"creative_media":0.05,"public_ngo":0.15,"academia_research":0.10,"luxury_retail_hospitality":0.05},
        "cities": {
            "Geneva":0.40,"Lausanne":0.15,"Zurich":0.10,"Basel":0.08,"Neuchatel":0.06,"Fribourg":0.05,"Lugano":0.05,"Sion":0.04,"Montreux":0.04,"Nyon":0.03
        }
    },
    "United States": {
        "fr_pop_weight": 0.12,
        "industry_weights": {"tech":0.24,"finance":0.28,"consulting":0.15,"industry":0.06,"creative_media":0.12,"public_ngo":0.03,"academia_research":0.07,"luxury_retail_hospitality":0.05},
        "cities": {
            "New York":0.40,"San Francisco":0.15,"Los Angeles":0.10,"Miami":0.08,"Boston":0.06,"Chicago":0.05,"Washington":0.05,"Seattle":0.04,"Austin":0.04,"Atlanta":0.03
        }
    },
    "Canada": {
        "fr_pop_weight": 0.07,
        "industry_weights": {"tech":0.26,"finance":0.16,"consulting":0.12,"industry":0.10,"creative_media":0.18,"public_ngo":0.05,"academia_research":0.08,"luxury_retail_hospitality":0.05},
        "cities": {
            "Montreal":0.40,"Toronto":0.15,"Vancouver":0.10,"Ottawa":0.08,"Quebec City":0.06,"Calgary":0.05,"Edmonton":0.05,"Mississauga":0.04,"Winnipeg":0.04,"Halifax":0.03
        }
    },
    "Germany": {
        "fr_pop_weight": 0.07,
        "industry_weights": {"tech":0.22,"finance":0.15,"consulting":0.15,"industry":0.30,"creative_media":0.05,"public_ngo":0.03,"academia_research":0.07,"luxury_retail_hospitality":0.03},
        "cities": {
            "Berlin":0.40,"Frankfurt":0.15,"Munich":0.10,"Stuttgart":0.08,"Hamburg":0.06,"Dusseldorf":0.05,"Cologne":0.05,"Bonn":0.04,"Heidelberg":0.04,"Leipzig":0.03
        }
    },
    "Spain": {
        "fr_pop_weight": 0.06,
        "industry_weights": {"tech":0.22,"finance":0.14,"consulting":0.18,"industry":0.10,"creative_media":0.12,"public_ngo":0.06,"academia_research":0.06,"luxury_retail_hospitality":0.12},
        "cities": {
            "Barcelona":0.40,"Madrid":0.15,"Valencia":0.10,"Seville":0.08,"Malaga":0.06,"Bilbao":0.05,"Alicante":0.05,"Palma de Mallorca":0.04,"Granada":0.04,"Zaragoza":0.03
        }
    },
    "Morocco": {
        "fr_pop_weight": 0.05,
        "industry_weights": {"tech":0.14,"finance":0.22,"consulting":0.20,"industry":0.20,"creative_media":0.06,"public_ngo":0.07,"academia_research":0.06,"luxury_retail_hospitality":0.05},
        "cities": {
            "Casablanca":0.40,"Rabat":0.15,"Marrakesh":0.10,"Tangier":0.08,"Agadir":0.06,"Fes":0.05,"Meknes":0.05,"Oujda":0.04,"Kenitra":0.04,"Mohammedia":0.03
        }
    },
    "Luxembourg": {
        "fr_pop_weight": 0.02,
        "industry_weights": {"tech":0.12,"finance":0.55,"consulting":0.15,"industry":0.06,"creative_media":0.02,"public_ngo":0.02,"academia_research":0.05,"luxury_retail_hospitality":0.03},
        "cities": {
            "Luxembourg City":0.40,"Esch-sur-Alzette":0.15,"Differdange":0.10,"Dudelange":0.08,"Bettembourg":0.06,"Ettelbruck":0.05,"Diekirch":0.05,"Rumelange":0.04,"Strassen":0.04,"Bertrange":0.03
        }
    },
    "Portugal": {
        "fr_pop_weight": 0.02,
        "industry_weights": {"tech":0.28,"finance":0.12,"consulting":0.15,"industry":0.06,"creative_media":0.10,"public_ngo":0.05,"academia_research":0.04,"luxury_retail_hospitality":0.20},
        "cities": {
            "Lisbon":0.40,"Porto":0.15,"Faro":0.10,"Coimbra":0.08,"Braga":0.06,"Aveiro":0.05,"Setubal":0.05,"Funchal":0.04,"Cascais":0.04,"Sintra":0.03
        }
    },
    "China": {
        "fr_pop_weight": 0.04,
        "industry_weights": {"tech":0.28,"finance":0.22,"consulting":0.18,"industry":0.22,"creative_media":0.03,"public_ngo":0.02,"academia_research":0.03,"luxury_retail_hospitality":0.02},
        "cities": {
            "Shanghai":0.40,"Beijing":0.15,"Shenzhen":0.10,"Guangzhou":0.08,"Chengdu":0.06,"Hangzhou":0.05,"Wuhan":0.05,"Nanjing":0.04,"Tianjin":0.04,"Hong Kong":0.03
        }
    },
    "Japan": {
        "fr_pop_weight": 0.03,
        "industry_weights": {"tech":0.30,"finance":0.18,"consulting":0.15,"industry":0.22,"creative_media":0.05,"public_ngo":0.02,"academia_research":0.06,"luxury_retail_hospitality":0.02},
        "cities": {
            "Tokyo":0.40,"Osaka":0.15,"Yokohama":0.10,"Kyoto":0.08,"Nagoya":0.06,"Fukuoka":0.05,"Sapporo":0.05,"Kobe":0.04,"Hiroshima":0.04,"Sendai":0.03
        }
    },
    "Netherlands": {
        "fr_pop_weight": 0.03,
        "industry_weights": {"tech":0.28,"finance":0.24,"consulting":0.18,"industry":0.10,"creative_media":0.07,"public_ngo":0.03,"academia_research":0.07,"luxury_retail_hospitality":0.03},
        "cities": {
            "Amsterdam":0.40,"The Hague":0.15,"Rotterdam":0.10,"Utrecht":0.08,"Eindhoven":0.06,"Maastricht":0.05,"Groningen":0.05,"Leiden":0.04,"Delft":0.04,"Haarlem":0.03
        }
    },
    "Italy": {
        "fr_pop_weight": 0.03,
        "industry_weights": {"tech":0.18,"finance":0.15,"consulting":0.15,"industry":0.28,"creative_media":0.05,"public_ngo":0.04,"academia_research":0.05,"luxury_retail_hospitality":0.10},
        "cities": {
            "Milan":0.40,"Rome":0.15,"Turin":0.10,"Florence":0.08,"Bologna":0.06,"Naples":0.05,"Genoa":0.05,"Padua":0.04,"Verona":0.04,"Bari":0.03
        }
    },
    "United Arab Emirates": {
        "fr_pop_weight": 0.03,
        "industry_weights": {"tech":0.16,"finance":0.22,"consulting":0.20,"industry":0.08,"creative_media":0.05,"public_ngo":0.03,"academia_research":0.03,"luxury_retail_hospitality":0.23},
        "cities": {
            "Dubai":0.40,"Abu Dhabi":0.15,"Sharjah":0.10,"Ajman":0.08,"Ras Al Khaimah":0.06,"Fujairah":0.05,"Al Ain":0.05,"Umm Al Quwain":0.04,"Jebel Ali":0.04,"Khor Fakkan":0.03
        }
    },
    "Algeria": {
        "fr_pop_weight": 0.03,
        "industry_weights": {"tech":0.12,"finance":0.12,"consulting":0.16,"industry":0.34,"creative_media":0.05,"public_ngo":0.12,"academia_research":0.06,"luxury_retail_hospitality":0.03},
        "cities": {
            "Algiers":0.40,"Oran":0.15,"Constantine":0.10,"Annaba":0.08,"Blida":0.06,"Tizi Ouzou":0.05,"Setif":0.05,"Bejaia":0.04,"Tlemcen":0.04,"Batna":0.03
        }
    },
    "Tunisia": {
        "fr_pop_weight": 0.03,
        "industry_weights": {"tech":0.22,"finance":0.16,"consulting":0.20,"industry":0.14,"creative_media":0.05,"public_ngo":0.08,"academia_research":0.10,"luxury_retail_hospitality":0.05},
        "cities": {
            "Tunis":0.40,"Sousse":0.15,"Sfax":0.10,"Nabeul":0.08,"Monastir":0.06,"Bizerte":0.05,"Hammamet":0.05,"Kairouan":0.04,"Gabes":0.04,"Mahdia":0.03
        }
    },
    "Senegal": {
        "fr_pop_weight": 0.02,
        "industry_weights": {"tech":0.12,"finance":0.12,"consulting":0.18,"industry":0.10,"creative_media":0.10,"public_ngo":0.26,"academia_research":0.08,"luxury_retail_hospitality":0.04},
        "cities": {
            "Dakar":0.40,"Saint-Louis":0.15,"Thies":0.10,"Mbour":0.08,"Ziguinchor":0.06,"Kaolack":0.05,"Rufisque":0.05,"Saly":0.04,"Touba":0.04,"Pikine":0.03
        }
    },
    "Ivory Coast": {
        "fr_pop_weight": 0.02,
        "industry_weights": {"tech":0.12,"finance":0.22,"consulting":0.22,"industry":0.25,"creative_media":0.05,"public_ngo":0.07,"academia_research":0.05,"luxury_retail_hospitality":0.02},
        "cities": {
            "Abidjan":0.40,"Bouake":0.15,"San Pedro":0.10,"Yamoussoukro":0.08,"Daloa":0.06,"Korhogo":0.05,"Man":0.05,"Gagnoa":0.04,"Abengourou":0.04,"Anyama":0.03
        }
    },
    "Australia": {
        "fr_pop_weight": 0.01,
        "industry_weights": {"tech":0.24,"finance":0.16,"consulting":0.18,"industry":0.16,"creative_media":0.06,"public_ngo":0.04,"academia_research":0.08,"luxury_retail_hospitality":0.08},
        "cities": {
            "Sydney":0.40,"Melbourne":0.15,"Brisbane":0.10,"Perth":0.08,"Adelaide":0.06,"Canberra":0.05,"Gold Coast":0.05,"Newcastle":0.04,"Hobart":0.04,"Darwin":0.03
        }
    }
}

schools = {
    "commerce": [
        ("HEC Paris","Jouy-en-Josas","France"),
        ("ESSEC Business School","Cergy","France"),
        ("ESCP Business School","Paris","France"),
        ("EDHEC Business School","Lille","France"),
        ("EMLYON Business School","Lyon","France"),
        ("Audencia Business School","Nantes","France"),
        ("NEOMA Business School","Reims","France"),
        ("KEDGE Business School","Bordeaux","France"),
        ("SKEMA Business School","Lille","France"),
        ("Montpellier Business School","Montpellier","France"),
        ("ICN Business School","Nancy","France"),
        ("Toulouse Business School","Toulouse","France"),
        ("ISC Paris Business School","Paris","France"),
        ("INSEEC Business School","Paris","France"),
        ("Rennes School of Business","Rennes","France"),
        ("Grenoble Ecole de Management","Grenoble","France"),
        ("Excelia Business School","La Rochelle","France"),
        ("EM Strasbourg Business School","Strasbourg","France"),
        ("PSB Paris School of Business","Paris","France"),
        ("ESSCA School of Management","Angers","France")
    ],

    "finance": [
        ("Université Paris-Dauphine PSL","Paris","France"),
        ("ENSAE Paris","Palaiseau","France"),
        ("ENSAI","Rennes","France"),
        ("IAE Paris Sorbonne Business School","Paris","France"),
        ("IAE Aix-Marseille","Aix-en-Provence","France"),
        ("IAE Lyon School of Management","Lyon","France"),
        ("ESLSCA Business School","Paris","France"),
        ("ESGF - École de Gestion et Finance","Paris","France"),
        ("ESILV - École Supérieure d'Ingénieurs Léonard de Vinci","Paris-La Défense","France"),
        ("EISTI (CY Tech)","Cergy","France")
    ],

    "tech": [
        ("EPITA - École d'Ingénieurs en Informatique","Paris","France"),
        ("Efrei Paris - École d’Ingénieurs du Numérique","Villejuif","France"),
        ("ESIEA - École d’Ingénieurs du Monde Numérique","Paris/Laval","France"),
        ("ISIMA - Institut Supérieur d’Informatique","Clermont-Ferrand","France"),
        ("IMT Atlantique","Brest","France"),
        ("IMT Nord Europe","Douai","France"),
        ("Télécom Paris","Palaiseau","France"),
        ("Télécom SudParis","Évry","France"),
        ("ENSEEIHT (INP Toulouse)","Toulouse","France"),
        ("CY Tech","Cergy","France")
    ],

    "cybersecurite": [
        ("ENSIBS - École Nationale Supérieure d’Ingénieurs de Bretagne Sud","Vannes","France"),
        ("ESIEE Paris","Noisy-le-Grand","France"),
        ("EPF - École d’Ingénieur-e-s","Sceaux","France"),
        ("ECE Paris","Paris","France"),
        ("INSA Lyon","Villeurbanne","France"),
        ("INSA Rennes","Rennes","France"),
        ("EFREI Tech & Management","Villejuif","France"),
        ("Campus Cyber (partenariats écoles)","La Défense","France"),
        ("Institut Mines-Télécom Business School","Évry","France"),
        ("CY Tech (pôle cybersécurité)","Cergy","France")
    ]
}

diplomes = {
#("Nom du diplôme", durée_en_années, "Type")   
    "commerce": [
        ("BTS Commerce International",2,"BTS"),
        ("BTS Management Commercial Opérationnel",2,"BTS"),
        ("BTS Négociation et Digitalisation de la Relation Client",2,"BTS"),
        ("BUT Techniques de Commercialisation",3,"BUT"),
        ("Licence Économie et Gestion",3,"Licence"),
        ("Licence Administration Publique",3,"Licence"),
        ("Licence Science Politique",3,"Licence"),
        ("Master Marketing",5,"Master"),
        ("Master Ressources Humaines",5,"Master"),
        ("Master Management International",5,"Master"),
        ("Master Commerce Électronique",5,"Master"),
        ("MBA Management",5,"MBA"),
        ("MBA Marketing Digital",5,"MBA"),
        ("MBA International Business",5,"MBA"),
        ("MBA Entrepreneuriat",5,"MBA"),
        ("MBA Management du Luxe",5,"MBA"),
        ("MBA Stratégie et Consulting",5,"MBA")
    ],

    "finance": [
        ("BTS Comptabilité et Gestion",2,"BTS"),
        ("BTS Banque",2,"BTS"),
        ("BTS Assurance",2,"BTS"),
        ("BUT Gestion des Entreprises et des Administrations",3,"BUT"),
        ("Licence Droit",3,"Licence"),
        ("Licence Économie et Gestion",3,"Licence"),
        ("Master Finance",5,"Master"),
        ("Master Comptabilité, Contrôle, Audit",5,"Master"),
        ("Master Droit des Affaires",5,"Master"),
        ("MBA Finance",5,"MBA"),
        ("MBA Audit et Contrôle",5,"MBA"),
        ("Université Paris-Dauphine PSL (parcours Finance)",5,"Master"),
        ("Doctorat en Économie",8,"Doctorat"),
        ("Doctorat en Sciences de Gestion",8,"Doctorat"),
        ("Doctorat en Droit",8,"Doctorat")
    ],

    "tech": [
        ("BTS Services Informatiques aux Organisations",2,"BTS"),
        ("BTS Systèmes Numériques",2,"BTS"),
        ("BUT Informatique",3,"BUT"),
        ("BUT Réseaux et Télécommunications",3,"BUT"),
        ("BUT Génie Électrique et Informatique Industrielle",3,"BUT"),
        ("BUT Génie Mécanique et Productique",3,"BUT"),
        ("BUT Génie Civil - Construction Durable",3,"BUT"),
        ("Licence Informatique",3,"Licence"),
        ("Licence Mathématiques",3,"Licence"),
        ("Licence Physique",3,"Licence"),
        ("Master Informatique",5,"Master"),
        ("Master Intelligence Artificielle",5,"Master"),
        ("Master Data Science",5,"Master"),
        ("Master Réseaux et Sécurité",5,"Master"),
        ("Master Génie Civil",5,"Master"),
        ("Master Génie Mécanique",5,"Master"),
        ("Diplôme d’Ingénieur en Informatique",5,"Diplôme d’ingénieur"),
        ("Diplôme d’Ingénieur en Génie Civil",5,"Diplôme d’ingénieur"),
        ("Diplôme d’Ingénieur en Aéronautique",5,"Diplôme d’ingénieur"),
        ("Diplôme d’Ingénieur en Mécanique",5,"Diplôme d’ingénieur"),
        ("Diplôme d’Ingénieur en Électronique",5,"Diplôme d’ingénieur"),
        ("Diplôme d’Ingénieur en Mathématiques Appliquées",5,"Diplôme d’ingénieur"),
        ("Diplôme d’Ingénieur en Télécommunications",5,"Diplôme d’ingénieur"),
        ("MBA Data & IA",5,"MBA"),
        ("Doctorat en Informatique",8,"Doctorat"),
        ("Doctorat en Sciences de l’Ingénieur",8,"Doctorat"),
        ("Doctorat en Sciences",8,"Doctorat")
    ],

    "cybersecurite": [
        ("BUT Réseaux et Télécommunications",3,"BUT"),
        ("Licence Informatique",3,"Licence"),
        ("Master Réseaux et Sécurité",5,"Master"),
        ("Diplôme d’Ingénieur en Cybersécurité",5,"Diplôme d’ingénieur"),
        ("Diplôme d’Ingénieur en Télécommunications",5,"Diplôme d’ingénieur"),
        ("MBA Data & IA",5,"MBA")
    ],

    "sciences_humaines_sante": [
        ("BTS Support à l’Action Managériale",2,"BTS"),
        ("BUT Carrières Juridiques",3,"BUT"),
        ("BUT Information-Communication",3,"BUT"),
        ("Licence Psychologie",3,"Licence"),
        ("Licence Histoire",3,"Licence"),
        ("Licence Géographie",3,"Licence"),
        ("Licence Langues Étrangères Appliquées",3,"Licence"),
        ("Licence Sciences de l’Éducation",3,"Licence"),
        ("Licence Lettres Modernes",3,"Licence"),
        ("Licence Sciences de la Vie",3,"Licence"),
        ("Licence Sciences de la Terre",3,"Licence"),
        ("Licence Chimie",3,"Licence"),
        ("Licence Sciences pour l’Ingénieur",3,"Licence"),
        ("Licence STAPS",3,"Licence"),
        ("Licence Arts du Spectacle",3,"Licence"),
        ("Licence Musique et Musicologie",3,"Licence"),
        ("Master Psychologie Clinique",5,"Master"),
        ("Master Neurosciences",5,"Master"),
        ("Master Biologie Santé",5,"Master"),
        ("Master Sciences de l’Éducation",5,"Master"),
        ("Doctorat en Psychologie",8,"Doctorat"),
        ("Doctorat en Lettres",8,"Doctorat"),
        ("Doctorat en Sciences Politiques",8,"Doctorat"),
        ("Doctorat en Médecine",9,"Doctorat"),
        ("Doctorat en Pharmacie",9,"Doctorat")
    ]
}

companies_by_industry_country = {
    "tech": {
        "United Kingdom": [("ARM",0.35),("Sage",0.25),("BT Group",0.20),("Darktrace",0.10),("Ocado Tech",0.10)],
        "Belgium": [("Proximus",0.40),("Barco",0.30),("bpost Digital",0.15),("EVS Broadcast",0.15)],
        "Switzerland": [("Logitech",0.45),("Temenos",0.30),("Swisscom",0.15),("SUSE",0.10)],
        "United States": [("Apple",0.20),("Microsoft",0.20),("Alphabet (Google)",0.20),("Amazon",0.20),("NVIDIA",0.20)],
        "Canada": [("Shopify",0.45),("OpenText",0.30),("Lightspeed",0.15),("BlackBerry",0.10)],
        "Germany": [("SAP",0.45),("TeamViewer",0.20),("Software AG",0.20),("Delivery Hero Tech",0.15)],
        "Spain": [("Telefónica Tech",0.40),("Amadeus IT Group",0.35),("Glovo Tech",0.15),("Kyndryl Spain",0.10)],
        "Morocco": [("Maroc Telecom",0.45),("inwi",0.25),("Orange Maroc",0.20),("HPS",0.10)],
        "Luxembourg": [("SES",0.40),("RTL Group (Tech)",0.30),("Talkwalker",0.30)],
        "Portugal": [("OutSystems",0.55),("Farfetch Tech",0.30),("Feedzai",0.15)],
        "China": [("Huawei",0.30),("Tencent",0.25),("Baidu",0.20),("Xiaomi",0.15),("Alibaba Cloud",0.10)],
        "Japan": [("Sony",0.30),("Nintendo",0.25),("Fujitsu",0.20),("Rakuten",0.15),("NTT Data Japan",0.10)],
        "Netherlands": [("ASML",0.45),("NXP Semiconductors",0.30),("Adyen Tech",0.15),("Booking Holdings (Tech NL)",0.10)],
        "Italy": [("STMicroelectronics",0.45),("Reply",0.25),("Engineering Ingegneria",0.20),("Leonardo Electronics",0.10)],
        "United Arab Emirates": [("e& (Etisalat)",0.45),("Careem",0.30),("du",0.25)],
        "Algeria": [("Djezzy",0.45),("Ooredoo Algeria",0.30),("Algérie Télécom",0.25)],
        "Tunisia": [("Telnet Holding",0.45),("Ooredoo Tunisia",0.30),("Tunisie Télécom",0.25)],
        "Senegal": [("Sonatel (Orange)",0.55),("Wave Mobile Money",0.25),("Free Sénégal",0.20)],
        "Ivory Coast": [("Orange Côte d’Ivoire",0.50),("MTN Côte d’Ivoire",0.30),("Moov Africa",0.20)],
        "Australia": [("Atlassian",0.55),("WiseTech Global",0.30),("Canva",0.15)]
    },

    "finance": {
        "United Kingdom": [("HSBC",0.35),("Barclays",0.25),("Lloyds Banking Group",0.20),("Standard Chartered",0.20)],
        "Belgium": [("KBC",0.45),("Belfius",0.30),("BNP Paribas Fortis",0.25)],
        "Switzerland": [("UBS",0.45),("Zurich Insurance",0.30),("Swiss Re",0.25)],
        "United States": [("JPMorgan Chase",0.30),("Bank of America",0.25),("Citigroup",0.20),("Goldman Sachs",0.15),("Visa",0.10)],
        "Canada": [("RBC",0.40),("TD Bank",0.35),("Scotiabank",0.25)],
        "Germany": [("Deutsche Bank",0.40),("Allianz",0.35),("Commerzbank",0.25)],
        "Spain": [("Santander",0.50),("BBVA",0.35),("CaixaBank",0.15)],
        "Morocco": [("Attijariwafa Bank",0.45),("Banque Populaire (BCP)",0.35),("BMCE Bank of Africa",0.20)],
        "Luxembourg": [("Banque Internationale à Luxembourg (BIL)",0.35),("Clearstream",0.35),("RBC Investor & Treasury Services (Lux)",0.30)],
        "Portugal": [("Millennium bcp",0.45),("Caixa Geral de Depósitos",0.35),("Novo Banco",0.20)],
        "China": [("ICBC",0.40),("Ping An",0.35),("Bank of China",0.25)],
        "Japan": [("MUFG",0.45),("Nomura",0.30),("Mizuho",0.25)],
        "Netherlands": [("ING",0.55),("ABN AMRO",0.30),("Rabobank",0.15)],
        "Italy": [("Intesa Sanpaolo",0.50),("UniCredit",0.35),("Generali",0.15)],
        "United Arab Emirates": [("Emirates NBD",0.45),("ADCB",0.30),("First Abu Dhabi Bank",0.25)],
        "Algeria": [("Banque Extérieure d’Algérie",0.45),("Banque Nationale d’Algérie",0.30),("BNP Paribas El Djazaïr",0.25)],
        "Tunisia": [("BIAT",0.45),("Amen Bank",0.30),("ATB",0.25)],
        "Senegal": [("BICIS (BNP Paribas)",0.45),("Bank of Africa Sénégal",0.30),("Société Générale Sénégal",0.25)],
        "Ivory Coast": [("Société Générale CI",0.45),("NSIA Banque",0.30),("Bank of Africa CI",0.25)],
        "Australia": [("Commonwealth Bank",0.45),("Westpac",0.30),("Macquarie",0.25)]
    },

    "consulting": {
        "United Kingdom": [("Capita",0.40),("PA Consulting",0.30),("Kainos UK",0.30)],
        "Belgium": [("Delaware Consulting",0.45),("Sia Partners Belgium",0.30),("Business & Decision Belgium",0.25)],
        "Switzerland": [("Zühlke",0.45),("ELCA Consulting",0.30),("Eraneos (ex-Awake)",0.25)],
        "United States": [("McKinsey & Company",0.40),("Bain & Company",0.30),("Boston Consulting Group",0.30)],
        "Canada": [("CGI Business Consulting",0.50),("Deloitte Canada Consulting",0.25),("KPMG Canada Advisory",0.25)],
        "Germany": [("Roland Berger",0.45),("BearingPoint Germany",0.30),("Capgemini Germany Consulting",0.25)],
        "Spain": [("Indra",0.50),("everis/NTT DATA Spain",0.30),("Minsait",0.20)],
        "Morocco": [("OCP Solutions/Consulting",0.45),("S2M Services",0.30),("WeLearn/Consulting",0.25)],
        "Luxembourg": [("PwC Luxembourg Advisory",0.40),("Deloitte Luxembourg Consulting",0.30),("EY Luxembourg Consulting",0.30)],
        "Portugal": [("Noesis (Altia)",0.45),("Novabase",0.30),("Deloitte Portugal Consulting",0.25)],
        "China": [("Huawei Consulting",0.40),("Deloitte China Consulting",0.30),("PwC China Consulting",0.30)],
        "Japan": [("NTT DATA Consulting",0.45),("Nomura Research Institute (NRI)",0.30),("Abeam Consulting",0.25)],
        "Netherlands": [("Capgemini Invent NL",0.40),("KPMG Advisory NL",0.30),("Ordina",0.30)],
        "Italy": [("Reply Consulting",0.50),("Accenture Italy",0.30),("BIP Consulting",0.20)],
        "United Arab Emirates": [("Strategy& Middle East",0.40),("Oliver Wyman ME",0.30),("AlixPartners ME",0.30)],
        "Algeria": [("EY Algeria Advisory",0.40),("PwC Algeria Advisory",0.30),("KPMG Algeria Advisory",0.30)],
        "Tunisia": [("Telnet Consulting",0.45),("Wevioo",0.30),("VERMEG Services",0.25)],
        "Senegal": [("Deloitte Senegal Consulting",0.40),("KPMG Senegal Advisory",0.30),("ISM Consulting",0.30)],
        "Ivory Coast": [("KPMG CI Advisory",0.40),("Mazars CI",0.30),("Deloitte CI Consulting",0.30)],
        "Australia": [("Deloitte Australia Consulting",0.40),("PwC Australia Consulting",0.30),("Capgemini Australia",0.30)]
    },

    "industry": {
        "United Kingdom": [("Rolls-Royce",0.40),("BAE Systems",0.30),("Unilever UK (Indus)",0.30)],
        "Belgium": [("Solvay (BE ops)",0.40),("UCB",0.30),("AB InBev (Ops)",0.30)],
        "Switzerland": [("ABB",0.45),("Holcim",0.30),("Nestlé Ops CH",0.25)],
        "United States": [("General Electric",0.35),("Caterpillar",0.35),("Boeing",0.30)],
        "Canada": [("Bombardier",0.45),("CAE",0.30),("Magna International",0.25)],
        "Germany": [("Siemens",0.45),("Bosch",0.30),("Volkswagen Group (Ops)",0.25)],
        "Spain": [("Iberdrola (Ops)",0.40),("Ferrovial",0.30),("Acciona",0.30)],
        "Morocco": [("OCP Group",0.60),("Managem",0.25),("Lesieur Cristal (Indus)",0.15)],
        "Luxembourg": [("ArcelorMittal",0.60),("Cargolux (Ops)",0.25),("Goodyear Luxembourg",0.15)],
        "Portugal": [("EDP (Ops)",0.45),("Navigator Company",0.30),("Galp (Ops)",0.25)],
        "China": [("State Grid (Ops)",0.35),("PetroChina (Ops)",0.35),("CRRC",0.30)],
        "Japan": [("Toyota (Ops)",0.40),("Mitsubishi Heavy Industries",0.35),("Hitachi (Ops)",0.25)],
        "Netherlands": [("Shell NL (Ops)",0.45),("Philips (Ops)",0.30),("ASML Ops NL",0.25)],
        "Italy": [("Enel (Ops)",0.40),("Leonardo (Aero)",0.35),("Pirelli",0.25)],
        "United Arab Emirates": [("Emirates Steel",0.40),("ENOC (Ops)",0.30),("Masdar (Ops)",0.30)],
        "Algeria": [("Sonatrach",0.60),("Sonelgaz",0.25),("Cevital (Indus)",0.15)],
        "Tunisia": [("Groupe Loukil (Indus)",0.40),("STEG (Ops)",0.35),("One Tech Group",0.25)],
        "Senegal": [("SDE/SONES (Ops)",0.40),("SAR (Raffinerie)",0.35),("Société Nationale des Chemins de Fer",0.25)],
        "Ivory Coast": [("CI Energies",0.45),("SIFCA (Agro-indus)",0.30),("CIE (Électricité)",0.25)],
        "Australia": [("BHP",0.45),("Rio Tinto (AU Ops)",0.30),("Fortescue",0.25)]
    },

    "creative_media": {
        "United Kingdom": [("BBC",0.45),("ITV",0.30),("WPP",0.25)],
        "Belgium": [("RTBF",0.45),("DPG Media",0.30),("RTL Belgium",0.25)],
        "Switzerland": [("SRG SSR",0.45),("Ringier",0.30),("TX Group",0.25)],
        "United States": [("Netflix",0.35),("Disney",0.35),("Warner Bros. Discovery",0.30)],
        "Canada": [("CBC/Radio-Canada",0.45),("Bell Media",0.30),("Corus",0.25)],
        "Germany": [("Bertelsmann",0.45),("ProSiebenSat.1",0.30),("Axel Springer",0.25)],
        "Spain": [("Atresmedia",0.45),("Mediaset España",0.30),("Prisa",0.25)],
        "Morocco": [("2M",0.45),("SNRT",0.30),("Havas Morocco",0.25)],
        "Luxembourg": [("RTL Group",0.70),("Editpress",0.30)],
        "Portugal": [("RTP",0.40),("Impresa (SIC)",0.35),("Prisa Portugal (Media Capital)",0.25)],
        "China": [("Tencent Music/Video",0.40),("Bilibili",0.35),("iQIYI",0.25)],
        "Japan": [("Sony Music/Aniplex",0.40),("Toei",0.35),("Kadokawa",0.25)],
        "Netherlands": [("Talpa Network",0.45),("NOS",0.30),("DPG Media NL",0.25)],
        "Italy": [("RAI",0.45),("Mediaset",0.30),("Luxottica Media/Retail",0.25)],
        "United Arab Emirates": [("MBC Group (Dubai)",0.60),("Rotana Media (UAE ops)",0.40)],
        "Algeria": [("ENTV/EPTV",0.50),("Echorouk Media",0.30),("Ennahar",0.20)],
        "Tunisia": [("Attessia TV",0.40),("Mosaïque FM",0.35),("Hannibal TV",0.25)],
        "Senegal": [("RTS",0.45),("DMEDIA",0.30),("GFM",0.25)],
        "Ivory Coast": [("RTI",0.50),("Life TV",0.30),("Vibe Radio CI",0.20)],
        "Australia": [("ABC",0.45),("Nine Entertainment",0.30),("Seven West Media",0.25)]
    },

    "public_ngo": {
        # Institutions internationales: on met "International" pour mapper séparément si besoin
        "United Kingdom": [("British Council",0.50),("Amref UK",0.50)],
        "Belgium": [("European Commission (Brussels)",0.60),("NATO (Brussels)",0.40)],
        "Switzerland": [("WHO (Geneva)",0.35),("UNHCR (Geneva)",0.35),("ICRC (Geneva)",0.30)],
        "United States": [("World Bank (DC)",0.50),("UNDP USA Ops",0.50)],
        "Canada": [("UNICEF Canada",0.50),("IDRC/CRDI",0.50)],
        "Germany": [("GIZ",0.60),("KfW Development Bank",0.40)],
        "Spain": [("AECID",0.60),("Cruz Roja Española",0.40)],
        "Morocco": [("Agence Marocaine de Coopération Internationale",0.60),("Fondation OCP",0.40)],
        "Luxembourg": [("LuxDev",0.60),("EU Court of Auditors (Lux)",0.40)],
        "Portugal": [("Camões, I.P.",0.60),("Fundação Calouste Gulbenkian",0.40)],
        "China": [("UN China Ops",0.50),("Red Cross Society of China",0.50)],
        "Japan": [("JICA",0.60),("Japan Foundation",0.40)],
        "Netherlands": [("Netherlands Red Cross",0.60),("SNV Netherlands Development Organisation",0.40)],
        "Italy": [("FAO (Rome)",0.60),("WFP (Rome)",0.40)],
        "United Arab Emirates": [("Dubai Cares",0.60),("Emirates Red Crescent",0.40)],
        "Algeria": [("Croissant-Rouge Algérien",0.60),("PNUD Algérie (Ops)",0.40)],
        "Tunisia": [("Croissant-Rouge Tunisien",0.60),("PNUD Tunisie (Ops)",0.40)],
        "Senegal": [("PNUD Sénégal (Dakar)",0.60),("Croix-Rouge Sénégalaise",0.40)],
        "Ivory Coast": [("PNUD Côte d’Ivoire",0.60),("Croix-Rouge CI",0.40)],
        "Australia": [("DFAT (aid program)",0.60),("Australian Red Cross",0.40)]
    },

    "academia_research": {
        "United Kingdom": [("University of Oxford",0.50),("University of Cambridge",0.50)],
        "Belgium": [("KU Leuven",0.50),("Université catholique de Louvain (UCLouvain)",0.50)],
        "Switzerland": [("ETH Zurich",0.50),("EPFL",0.50)],
        "United States": [("Harvard University",0.35),("MIT",0.35),("Stanford University",0.30)],
        "Canada": [("University of Toronto",0.50),("McGill University",0.50)],
        "Germany": [("Max Planck Society",0.50),("LMU Munich",0.50)],
        "Spain": [("Universidad Autónoma de Madrid",0.50),("Universitat de Barcelona",0.50)],
        "Morocco": [("UM6P",0.60),("Université Mohammed V",0.40)],
        "Luxembourg": [("University of Luxembourg",1.00)],
        "Portugal": [("University of Lisbon",0.50),("University of Porto",0.50)],
        "China": [("Tsinghua University",0.50),("Peking University",0.50)],
        "Japan": [("University of Tokyo",0.50),("Kyoto University",0.50)],
        "Netherlands": [("Delft University of Technology",0.50),("University of Amsterdam",0.50)],
        "Italy": [("Politecnico di Milano",0.50),("Sapienza University of Rome",0.50)],
        "United Arab Emirates": [("Khalifa University",0.60),("NYU Abu Dhabi",0.40)],
        "Algeria": [("USTHB",0.60),("Université d’Alger 1",0.40)],
        "Tunisia": [("Université de Carthage",0.60),("Université de Tunis El Manar",0.40)],
        "Senegal": [("Université Cheikh Anta Diop",0.70),("Université Gaston Berger",0.30)],
        "Ivory Coast": [("Université Félix Houphouët-Boigny",0.70),("INP-HB",0.30)],
        "Australia": [("University of Melbourne",0.50),("Australian National University",0.50)]
    },

    "luxury_retail_hospitality": {
        "United Kingdom": [("Burberry",0.45),("InterContinental Hotels Group (IHG)",0.55)],
        "Belgium": [("Delvaux",0.45),("Radisson Hotel Group (BE Ops)",0.55)],
        "Switzerland": [("Richemont",0.55),("Rolex",0.45)],
        "United States": [("Hilton",0.40),("Marriott International",0.60)],
        "Canada": [("Four Seasons Hotels",0.60),("Aritzia",0.40)],
        "Germany": [("Hugo Boss",0.50),("TUI (DE Ops)",0.50)],
        "Spain": [("Meliá Hotels",0.55),("Inditex (Zara)",0.45)],
        "Morocco": [("Royal Mansour (Hospitality)",0.55),("Managem Retail (Duty/Exp.)",0.45)],
        "Luxembourg": [("Cargolux (Duty/Travel Retail Ops)",0.50),("Luxair (Hospitality/Travel)",0.50)],
        "Portugal": [("Pestana Hotel Group",0.60),("Sonae (Retail)",0.40)],
        "China": [("Anta Sports",0.45),("Huazhu Hotels",0.55)],
        "Japan": [("Shiseido",0.50),("Fast Retailing (Uniqlo)",0.50)],
        "Netherlands": [("Booking Holdings (Travel Retail NL Ops)",0.50),("CitizenM Hotels",0.50)],
        "Italy": [("Prada",0.50),("Moncler",0.50)],
        "United Arab Emirates": [("Jumeirah Group",0.60),("Emaar Hospitality",0.40)],
        "Algeria": [("Air Algérie (Travel Retail Ops)",0.55),("Groupe Ben Yedder (Retail)",0.45)],
        "Tunisia": [("Magic Hotels & Resorts",0.60),("Poulina Group (Retail)",0.40)],
        "Senegal": [("Accor Sénégal (Ops)",0.60),("Onomo Hotels",0.40)],
        "Ivory Coast": [("Société des Palaces de Cocody",0.60),("Prosuma (Retail)",0.40)],
        "Australia": [("Qantas (Travel Retail/Hosp.)",0.50),("Crown Resorts",0.50)]
    }
}

job_titles_by_industry = {
    "tech": [
        ("Software Engineer",0.15),
        ("Frontend Developer",0.08),
        ("Backend Developer",0.08),
        ("Fullstack Developer",0.07),
        ("DevOps Engineer",0.07),
        ("Cloud Architect",0.06),
        ("Data Scientist",0.08),
        ("Machine Learning Engineer",0.07),
        ("Cybersecurity Analyst",0.07),
        ("IT Support Specialist",0.05),
        ("Product Manager (Tech)",0.07),
        ("QA Engineer",0.05),
        ("Systems Administrator",0.05)
    ],

    "finance": [
        ("Financial Analyst",0.12),
        ("Investment Banker",0.10),
        ("Trader",0.08),
        ("Portfolio Manager",0.08),
        ("Risk Analyst",0.08),
        ("Credit Analyst",0.07),
        ("Compliance Officer",0.07),
        ("Actuary",0.05),
        ("Auditor",0.08),
        ("Accountant",0.07),
        ("M&A Analyst",0.07),
        ("Private Equity Associate",0.06),
        ("Wealth Manager",0.07)
    ],

    "consulting": [
        ("Strategy Consultant",0.12),
        ("Management Consultant",0.12),
        ("Business Analyst",0.10),
        ("IT Consultant",0.08),
        ("Operations Consultant",0.08),
        ("Risk & Compliance Consultant",0.07),
        ("HR Consultant",0.06),
        ("Change Management Consultant",0.07),
        ("Project Manager (Consulting)",0.10),
        ("Digital Transformation Consultant",0.10),
        ("Sustainability Consultant",0.05),
        ("Innovation Consultant",0.05)
    ],

    "industry": [
        ("Process Engineer",0.12),
        ("Production Manager",0.10),
        ("Supply Chain Manager",0.10),
        ("Quality Assurance Engineer",0.08),
        ("Maintenance Engineer",0.08),
        ("R&D Engineer",0.08),
        ("Project Engineer",0.08),
        ("Industrial Designer",0.06),
        ("Health & Safety Officer",0.05),
        ("Plant Manager",0.07),
        ("Operations Manager",0.08),
        ("Mechanical Engineer",0.10)
    ],

    "creative_media": [
        ("Graphic Designer",0.12),
        ("Art Director",0.10),
        ("Video Editor",0.08),
        ("3D Artist",0.08),
        ("Game Designer",0.07),
        ("Animator",0.07),
        ("Sound Designer",0.06),
        ("Creative Director",0.08),
        ("Copywriter",0.07),
        ("Marketing Specialist",0.07),
        ("Social Media Manager",0.08),
        ("Content Producer",0.07),
        ("Photographer",0.05)
    ],

    "public_ngo": [
        ("Program Manager (NGO)",0.12),
        ("Project Officer",0.10),
        ("Field Coordinator",0.10),
        ("Monitoring & Evaluation Officer",0.08),
        ("Policy Advisor",0.08),
        ("Advocacy Officer",0.07),
        ("Fundraising Manager",0.07),
        ("Communications Officer",0.07),
        ("Logistics Coordinator",0.07),
        ("Humanitarian Affairs Officer",0.07),
        ("Research & Policy Analyst",0.07),
        ("Partnerships Manager",0.06),
        ("Gender Specialist",0.06)
    ],

    "academia_research": [
        ("PhD Student / Doctoral Researcher",0.12),
        ("Postdoctoral Researcher",0.10),
        ("Research Scientist",0.10),
        ("Assistant Professor",0.10),
        ("Associate Professor",0.08),
        ("Full Professor",0.08),
        ("Research Fellow",0.07),
        ("Teaching Assistant",0.07),
        ("Lecturer",0.08),
        ("Principal Investigator",0.06),
        ("Lab Manager",0.07),
        ("Academic Advisor",0.05),
        ("Visiting Scholar",0.02)
    ],

    "luxury_retail_hospitality": [
        ("Sales Associate (Luxury Retail)",0.12),
        ("Store Manager",0.10),
        ("Brand Ambassador",0.08),
        ("Merchandising Specialist",0.08),
        ("Hospitality Manager",0.08),
        ("Hotel General Manager",0.08),
        ("Guest Relations Officer",0.08),
        ("Concierge",0.07),
        ("Event Manager",0.07),
        ("Sommelier",0.05),
        ("Chef de Cuisine",0.05),
        ("Housekeeping Manager",0.07),
        ("Spa Manager",0.05)
    ]
}

certifications_by_industry = {
    "tech": [
        ("AWS Certified Solutions Architect",0.12),
        ("Microsoft Azure Administrator Associate",0.10),
        ("Google Cloud Professional Cloud Architect",0.08),
        ("Cisco CCNA",0.08),
        ("Cisco CCNP",0.06),
        ("CompTIA A+",0.06),
        ("CompTIA Network+",0.06),
        ("CompTIA Security+",0.08),
        ("ITIL Foundation",0.08),
        ("Scrum Master (PSM/CSM)",0.08),
        ("Oracle Certified Professional",0.05),
        ("Red Hat Certified Engineer (RHCE)",0.05),
        ("VMware VCP",0.05),
        ("Linux Professional Institute Certification (LPIC-1/2)",0.05)
    ],

    "finance": [
        ("CFA (Chartered Financial Analyst)",0.15),
        ("FRM (Financial Risk Manager)",0.12),
        ("CAIA (Chartered Alternative Investment Analyst)",0.08),
        ("CPA (Certified Public Accountant)",0.12),
        ("ACCA (Association of Chartered Certified Accountants)",0.12),
        ("CIMA (Chartered Institute of Management Accountants)",0.08),
        ("AMF Certification (France)",0.08),
        ("Certified Treasury Professional (CTP)",0.05),
        ("CIIA (Certified International Investment Analyst)",0.05),
        ("IFRS Diploma (ACCA)",0.05),
        ("Lean Six Sigma Green Belt (Finance ops)",0.05)
    ],

    "consulting": [
        ("PMP (Project Management Professional)",0.15),
        ("PRINCE2 Practitioner",0.12),
        ("Scrum Master (PSM/CSM)",0.10),
        ("Lean Six Sigma Green Belt",0.10),
        ("Lean Six Sigma Black Belt",0.08),
        ("Change Management Certification (Prosci)",0.08),
        ("TOGAF Enterprise Architect",0.08),
        ("ITIL Foundation",0.08),
        ("Business Analysis Certification (CBAP)",0.06),
        ("Certified Management Consultant (CMC)",0.05),
        ("Balanced Scorecard Professional",0.05),
        ("Design Thinking Certification (IDEO, IBM, etc.)",0.05)
    ],

    "industry": [
        ("Lean Six Sigma Green Belt",0.15),
        ("Lean Six Sigma Black Belt",0.12),
        ("ISO 9001 Lead Auditor",0.10),
        ("ISO 14001 Environmental Management",0.08),
        ("ISO 45001 Occupational Health & Safety",0.08),
        ("Project Management Professional (PMP)",0.08),
        ("Certified Supply Chain Professional (CSCP)",0.10),
        ("APICS CPIM (Production & Inventory Management)",0.10),
        ("Maintenance Reliability Professional (CMRP)",0.05),
        ("HSE Certification (Health, Safety, Environment)",0.05),
        ("Green Manufacturing Certification",0.04),
        ("Energy Management Professional (EMP)",0.05)
    ],

    "creative_media": [
        ("Adobe Certified Professional (Photoshop/Illustrator/After Effects)",0.20),
        ("Autodesk Certified User (Maya/3ds Max)",0.12),
        ("Unity Certified Associate",0.10),
        ("Unreal Engine Certification",0.10),
        ("Apple Certified Pro (Final Cut Pro)",0.08),
        ("Avid Media Composer Certification",0.08),
        ("Motion Graphics Certification (Adobe/School of Motion)",0.08),
        ("Google Ads Certification",0.06),
        ("Meta Blueprint Certification (Ads)",0.06),
        ("YouTube Creator Certification",0.05),
        ("Sound Engineering Certification (Pro Tools, Ableton)",0.07)
    ],

    "public_ngo": [
        ("Project Management for Development (PMD Pro)",0.15),
        ("Prince2 Practitioner (NGO context)",0.10),
        ("Sphere Standards Certification",0.08),
        ("Humanitarian Logistics Certification (CHL)",0.08),
        ("UN Training Certificates (e-learning, safety, HR)",0.10),
        ("Monitoring & Evaluation Certification (M&E)",0.10),
        ("Conflict Resolution / Mediation Certification",0.08),
        ("Child Protection Training (UNICEF/Save the Children)",0.06),
        ("ISO 26000 Social Responsibility",0.05),
        ("Language Proficiency (TOEFL/IELTS/DELF/DALF)",0.05),
        ("Gender & Diversity Certification",0.05),
        ("Human Rights Advocacy Certification",0.10)
    ],

    "academia_research": [
        ("PhD (Doctorat)",0.25),
        ("HDR (Habilitation à Diriger des Recherches)",0.10),
        ("Postdoctoral Fellowship (Marie Curie, JSPS, etc.)",0.08),
        ("CNU Section Accreditation (France)",0.05),
        ("CNRS Research Accreditation",0.05),
        ("Data Science Certification (Coursera, edX, etc.)",0.10),
        ("Machine Learning Specialization (Stanford/DeepLearning.AI)",0.10),
        ("Laboratory Safety Certification",0.05),
        ("Academic Publishing & Peer Review Training",0.05),
        ("Pedagogy & Teaching Certificate (Higher Ed)",0.07),
        ("Research Ethics Certification",0.05)
    ],

    "luxury_retail_hospitality": [
        ("WSET (Wine & Spirit Education Trust)",0.15),
        ("Certified Sommelier (Court of Master Sommeliers)",0.10),
        ("Hospitality Management Diploma (EHL, Vatel, etc.)",0.12),
        ("Certified Hotel Administrator (CHA)",0.08),
        ("Food Safety Certification (HACCP)",0.10),
        ("Customer Experience Management (CX)",0.10),
        ("Luxury Brand Management Certificate",0.10),
        ("Retail Management Certification",0.08),
        ("Supply Chain in Fashion (IFM, FIT)",0.07),
        ("Event Management Certification (MPI, ICCA)",0.05),
        ("Digital Luxury Marketing Certificate",0.05)
    ]
}

languages_mastery = {
    "French": 0.95,     # langue maternelle (quasi-tous les profils)
    "English": 0.85,    # langue la plus répandue chez les expatriés FR
    "Spanish": 0.40,    # forte présence (Espagne, Amérique latine)
    "German": 0.35,     # pays frontaliers, Allemagne/Suisse/Autriche
    "Italian": 0.25,    # Italie et proximité culturelle
    "Portuguese": 0.20, # Portugal, Brésil, Afrique lusophone
    "Arabic": 0.20,     # Maghreb et Moyen-Orient
    "Chinese (Mandarin)": 0.15, # Chine, business international
    "Japanese": 0.10,   # Japon, tech & business
    "Russian": 0.10,    # Europe de l’Est, business/énergie
    "Dutch": 0.10,      # Belgique, Pays-Bas, Luxembourg
    "Turkish": 0.08,    # Turquie, diaspora
    "Polish": 0.08,     # Europe centrale
    "Hindi": 0.07,      # Inde, IT et services
    "Swedish": 0.05,    # Scandinavie
    "Norwegian": 0.05,
    "Danish": 0.05,
    "Finnish": 0.04,
    "Greek": 0.05,
    "Korean": 0.05,
    "Hebrew": 0.04,
    "Czech": 0.04,
    "Hungarian": 0.04,
    "Romanian": 0.04,
    "Bulgarian": 0.03,
    "Ukrainian": 0.03,
    "Thai": 0.03,
    "Vietnamese": 0.03,
    "Indonesian": 0.03,
    "Swahili": 0.02,    # Afrique de l’Est
    "Wolof": 0.02,      # Sénégal
    "Bambara": 0.02,    # Afrique de l’Ouest
    "Other African languages": 0.05, # cluster générique
    "Other Asian languages": 0.05    # cluster générique
}

project_templates = {
    "tech": {
        "junior": [
            "Developed a {product} connected to a {system}",
            "Contributed to bug fixing on a {scope} application",
            "Implemented an API for {dept} using {cloud}"
        ],
        "mid": [
            "Migrated a {system} to {cloud}",
            "Optimized {data} pipeline for {focus}",
            "Integrated CI/CD pipelines for {product}"
        ],
        "senior": [
            "Led migration of {system} towards {cloud} for {dept}",
            "Architected {data} workflows supporting {product}",
            "Supervised security audits to improve {focus}"
        ],
        "manager": [
            "Managed cross-functional teams for {product} deployment",
            "Oversaw {system} modernization project for {dept}",
            "Defined cybersecurity roadmap for {scope} infrastructure"
        ],
        "director": [
            "Directed company-wide {cloud} transformation program",
            "Negotiated vendor contracts for {system} integration",
            "Defined digital strategy focusing on {focus}"
        ]
    },

    "finance": {
        "junior": [
            "Built {finance} models for {usecase}",
            "Prepared reporting with {bi}",
            "Assisted in {dept} with {finance}"
        ],
        "mid": [
            "Managed {finance} risk models for {usecase}",
            "Optimized {dept} processes using {bi}",
            "Automated reporting pipelines for {finance}"
        ],
        "senior": [
            "Led {usecase} project for {stakeholder}",
            "Designed {finance} framework for {dept}",
            "Supervised compliance reporting in {scope}"
        ],
        "manager": [
            "Managed a team implementing {finance} tools for {dept}",
            "Oversaw risk analysis {usecase} with {bi}",
            "Defined roadmap for {finance} modernization"
        ],
        "director": [
            "Directed global {finance} strategy",
            "Negotiated partnerships for {bi} deployment",
            "Defined {usecase} processes at {stakeholder} level"
        ]
    },

    "consulting": {
        "junior": [
            "Conducted benchmark study for {dept}",
            "Prepared client presentations on {usecase}",
            "Collected requirements from {stakeholder}"
        ],
        "mid": [
            "Designed target operating model for {dept}",
            "Implemented {system} upgrade for {usecase}",
            "Optimized workflows focusing on {focus}"
        ],
        "senior": [
            "Supervised transformation program for {dept}",
            "Defined {scope} architecture migration",
            "Led {usecase} workshops with {stakeholder}"
        ],
        "manager": [
            "Directed multi-year {system} modernization",
            "Oversaw consulting projects in {dept}",
            "Managed delivery of {cloud} migration program"
        ],
        "director": [
            "Defined consulting strategy for {stakeholder}",
            "Negotiated {scope} transformation with C-level",
            "Directed multi-country {usecase} program"
        ]
    },

    "industry": {
        "junior": [
            "Assisted in quality control for {product}",
            "Created technical drawings for {system}",
            "Monitored KPIs for {dept}"
        ],
        "mid": [
            "Optimized {scope} production workflows",
            "Implemented Lean Six Sigma in {dept}",
            "Supervised maintenance of {system}"
        ],
        "senior": [
            "Led {product} R&D for {dept}",
            "Oversaw supply chain project for {scope}",
            "Directed safety compliance audit in {dept}"
        ],
        "manager": [
            "Managed production of {product} across {scope}",
            "Defined investment plan for {system}",
            "Negotiated supplier contracts for {dept}"
        ],
        "director": [
            "Directed global {system} transformation",
            "Implemented {focus} strategy across plants",
            "Supervised Industry 4.0 {usecase} adoption"
        ]
    },

    "creative_media": {
        "junior": [
            "Designed visuals for {dept} campaigns",
            "Edited promotional video for {product}",
            "Created illustrations for {stakeholder}"
        ],
        "mid": [
            "Developed 3D assets for {product}",
            "Managed content calendar for {dept}",
            "Optimized engagement focusing on {focus}"
        ],
        "senior": [
            "Directed creative team on {product}",
            "Led visual identity project for {stakeholder}",
            "Managed marketing campaigns using {bi}"
        ],
        "manager": [
            "Oversaw creative production for {dept}",
            "Managed budgets for {product} campaign",
            "Supervised {scope} media projects"
        ],
        "director": [
            "Defined global creative strategy for {stakeholder}",
            "Negotiated media partnerships for {dept}",
            "Directed award-winning {product} launch"
        ]
    },

    "public_ngo": {
        "junior": [
            "Drafted reports for {stakeholder}",
            "Collected survey data in {scope} project",
            "Coordinated logistics for {dept}"
        ],
        "mid": [
            "Managed {dept} partnerships for NGO program",
            "Supervised field operations in {scope}",
            "Prepared funding application for {stakeholder}"
        ],
        "senior": [
            "Led crisis response program in {scope}",
            "Negotiated donor funding for {dept}",
            "Supervised compliance for {stakeholder}"
        ],
        "manager": [
            "Directed national program for {dept}",
            "Oversaw {scope} humanitarian project",
            "Developed strategic partnership with {stakeholder}"
        ],
        "director": [
            "Defined NGO strategy for {scope}",
            "Negotiated with {stakeholder} for {dept}",
            "Directed multi-country response project"
        ]
    },

    "academia_research": {
        "junior": [
            "Conducted literature review on {focus}",
            "Assisted in lab work for {usecase}",
            "Presented research at {stakeholder}"
        ],
        "mid": [
            "Published paper on {focus} using {data}",
            "Supervised students on {usecase} project",
            "Developed dataset for {dept} research"
        ],
        "senior": [
            "Led funded research on {focus}",
            "Secured grant for {usecase} in {dept}",
            "Directed collaboration with {stakeholder}"
        ],
        "manager": [
            "Headed department research on {focus}",
            "Managed partnerships with {stakeholder}",
            "Oversaw doctoral projects in {dept}"
        ],
        "director": [
            "Defined national research agenda for {dept}",
            "Negotiated {usecase} collaborations with {stakeholder}",
            "Directed Horizon program on {focus}"
        ]
    },

    "luxury_retail_hospitality": {
        "junior": [
            "Served clients in {scope} retail environment",
            "Assisted in hotel operations for {stakeholder}",
            "Organized {product} events for {dept}"
        ],
        "mid": [
            "Managed visual merchandising for {product}",
            "Supervised service quality in {dept}",
            "Trained staff focusing on {focus}"
        ],
        "senior": [
            "Directed VIP guest experience program",
            "Managed flagship {product} launch",
            "Designed loyalty program for {stakeholder}"
        ],
        "manager": [
            "Oversaw 5-star {scope} operations",
            "Directed expansion project for {dept}",
            "Supervised multimillion-euro {product} launch"
        ],
        "director": [
            "Set global luxury strategy for {stakeholder}",
            "Negotiated partnerships in {dept}",
            "Directed international {product} marketing"
        ]
    }
}

PROJECT_FILLERS = {
    "system": ["monolith", "microservices", "legacy CRM", "ERP"],
    "cloud": ["AWS", "Azure", "GCP"],
    "data": ["ETL", "ML", "streaming", "batch"],
    "dept": ["marketing", "finance", "ops", "HR"],
    "product": ["e-commerce website", "mobile app", "B2B platform", "internal dashboard"],
    "focus": ["performance", "accessibility", "security", "scalability"],
    "scope": ["internal", "external", "hybrid cloud", "on-prem"],
    "finance": ["DCF", "VaR", "budget forecasting", "ALM"],
    "usecase": ["valuation", "risk management", "due diligence", "reporting"],
    "bi": ["Power BI", "Tableau", "Looker"],
    "stakeholder": ["Executive Board", "Risk Committee", "Retail division", "Trading Desk"]
}

MAIL_PROVIDERS = {
    "public": [
        ("gmail.com", 0.45),
        ("outlook.com", 0.25),
        ("yahoo.com", 0.10),
        ("icloud.com", 0.05),
        ("protonmail.com", 0.05),
        ("hotmail.com", 0.05),
        ("live.com", 0.03),
        ("gmx.com", 0.02)
    ]
}

SKILLS_BY_INDUSTRY = {
    "tech": [
        "Python","JavaScript","Java","SQL","Git","Linux","Docker","Kubernetes",
        "CI/CD","Cloud AWS","Cloud Azure","Cloud GCP","REST API","Microservices"
    ],
    "finance": [
        "Financial Modeling","Excel","Python","SQL","IFRS","Valuation","Risk Analysis",
        "Bloomberg","Power BI","Tableau","VBA","Reporting","Compliance"
    ],
    "consulting": [
        "Strategy","Problem Solving","PowerPoint","Excel","Stakeholder Management",
        "Process Mapping","Lean","Change Management","PMO","Data Analysis"
    ],
    "industry": [
        "Lean","Six Sigma","Supply Chain","Maintenance","Quality","HSE","CAD",
        "PLC","Operations","Project Management","Process Engineering"
    ],
    "creative_media": [
        "Photoshop","Illustrator","After Effects","Premiere Pro","Blender","3D Modeling",
        "Motion Design","Storytelling","Social Media","Copywriting","Lighting"
    ],
    "public_ngo": [
        "Project Management","Grant Writing","Monitoring & Evaluation",
        "Humanitarian Standards","Logistics","Policy Analysis","Advocacy","Partnerships"
    ],
    "academia_research": [
        "Research Design","Statistics","Python","R","Scientific Writing","Teaching",
        "Peer Review","Data Analysis","Experimentation"
    ],
    "luxury_retail_hospitality": [
        "Customer Service","CRM","Sales","Visual Merchandising","Event Management",
        "Hospitality","F&B","Guest Relations","Team Leadership"
    ],
}


# === Extended dataset for sector coherence ===
def _extend_sector_reference():
    industries_reference.update({
        "healthcare_life_sciences": {
            "label": "Healthcare & Life Sciences",
            "aliases": ["healthcare","life sciences","biotech","pharma","medical"],
            "description": "Hospitals, biotechnology, pharmaceuticals, medtech, and clinical research organisations."
        },
        "green_energy_sustainability": {
            "label": "Green Energy & Sustainability",
            "aliases": ["green energy","renewable","sustainability","environment","climate"],
            "description": "Renewable energy companies, sustainable engineering, smart cities, and environmental consulting."
        }
    })

    schools.setdefault("tech", []).extend([
        ("Ecole 42","Paris","France"),
        ("Polytech Grenoble","Grenoble","France"),
        ("INSA Lyon","Lyon","France"),
        ("EPFL","Lausanne","Switzerland"),
        ("TU Munich","Munich","Germany")
    ])
    schools.setdefault("finance", []).extend([
        ("ESCP Finance","Paris","France"),
        ("Toulouse School of Economics","Toulouse","France"),
        ("HEC Lausanne","Lausanne","Switzerland"),
        ("Rotterdam School of Management","Rotterdam","Netherlands"),
        ("Cass Business School","London","United Kingdom")
    ])
    schools.setdefault("commerce", []).extend([
        ("ICD Business School","Paris","France"),
        ("ESSCA Budapest","Budapest","Hungary"),
        ("ESSEC Asia-Pacific","Singapore","Singapore")
    ])
    schools.setdefault("cybersecurite", []).extend([
        ("Paris School of Business Cyber","Paris","France"),
        ("EPITA Rennes","Rennes","France")
    ])
    schools.update({
        "sante": [
            ("Universite de Lille Medecine","Lille","France"),
            ("Universite de Lyon Medecine","Lyon","France"),
            ("Sorbonne Universite Sciences du Vivant","Paris","France"),
            ("Universite de Montreal Biomedical","Montreal","Canada"),
            ("KU Leuven Biomedical Sciences","Leuven","Belgium")
        ],
        "energie": [
            ("Mines Paris Energie","Paris","France"),
            ("IMT Lille Douai Energie","Douai","France"),
            ("INP Grenoble Energies","Grenoble","France"),
            ("TU Delft Sustainable Energy","Delft","Netherlands"),
            ("KTH Stockholm Energy","Stockholm","Sweden")
        ]
    })

    diplomes.setdefault("tech", []).extend([
        ("Master Intelligence Artificielle",2,"Master"),
        ("Master Genie Logiciel",2,"Master")
    ])
    diplomes.setdefault("finance", []).extend([
        ("Master Ingenierie Financiere",2,"Master"),
        ("Master Data Finance",2,"Master")
    ])
    diplomes.setdefault("commerce", []).extend([
        ("Master Marketing Digital",2,"Master"),
        ("MBA International Management",1,"MBA")
    ])
    diplomes.setdefault("cybersecurite", []).extend([
        ("Master Cyberdefense",2,"Master"),
        ("Mastere Expert en Cybersecurite",2,"Mastere")
    ])
    diplomes.update({
        "sante": [
            ("Licence Sciences de la vie",3,"Licence"),
            ("Master Biotechnologies",2,"Master"),
            ("Diplome Infirmier",3,"Diplome"),
            ("Master Sante Publique",2,"Master"),
            ("Doctorat Sciences du vivant",4,"Doctorat")
        ],
        "energie": [
            ("Master Energies Renouvelables",2,"Master"),
            ("Diplome Ingenieur Energetique",3,"Diplome"),
            ("Mastere Smart Grids",2,"Mastere"),
            ("Master Economie Verte",2,"Master")
        ]
    })

    job_titles_by_industry.setdefault("tech", []).extend([
        ("Data Engineer",0.06),
        ("Site Reliability Engineer",0.05),
        ("Product Owner",0.05)
    ])
    job_titles_by_industry.setdefault("finance", []).extend([
        ("Fintech Product Manager",0.05),
        ("ESG Analyst",0.05)
    ])
    job_titles_by_industry.setdefault("industry", []).extend([
        ("Industrial Project Manager",0.05),
        ("Process Safety Engineer",0.05)
    ])
    job_titles_by_industry.update({
        "healthcare_life_sciences": [
            ("Clinical Research Associate",0.10),
            ("Medical Affairs Specialist",0.08),
            ("Regulatory Affairs Manager",0.08),
            ("Healthcare Project Manager",0.10),
            ("Biomedical Engineer",0.08),
            ("Hospital Data Analyst",0.08),
            ("Public Health Consultant",0.08),
            ("Quality Manager Healthcare",0.08),
            ("Medical Device Product Owner",0.07),
            ("Laboratory Manager",0.07),
            ("Pharmacovigilance Officer",0.08)
        ],
        "green_energy_sustainability": [
            ("Renewable Energy Engineer",0.12),
            ("Sustainability Project Manager",0.12),
            ("Environmental Consultant",0.10),
            ("Smart Grid Analyst",0.08),
            ("Carbon Analyst",0.08),
            ("Energy Efficiency Specialist",0.10),
            ("Sustainable Supply Manager",0.10),
            ("Hydrogen Program Manager",0.08),
            ("Climate Data Scientist",0.12),
            ("Circular Economy Lead",0.10)
        ]
    })

    companies_by_industry_country.setdefault("tech", {}).setdefault("France", []).extend([
        ("OVHcloud",0.25),
        ("Doctolib",0.20),
        ("BlaBlaCar",0.18),
        ("Ledger",0.12),
        ("Back Market",0.25)
    ])
    companies_by_industry_country.setdefault("finance", {}).setdefault("France", []).extend([
        ("BNP Paribas",0.20),
        ("Societe Generale",0.20),
        ("BPCE",0.15),
        ("AXA",0.20),
        ("Credit Agricole",0.25)
    ])
    companies_by_industry_country.update({
        "healthcare_life_sciences": {
            "France": [
                ("Sanofi",0.25),
                ("Institut Pasteur",0.15),
                ("Servier",0.20),
                ("Medtronic France",0.15),
                ("BioMerieux",0.25)
            ],
            "Switzerland": [
                ("Novartis",0.30),
                ("Roche",0.30),
                ("Lonza",0.20),
                ("Biogen",0.20)
            ],
            "Canada": [
                ("Bausch Health",0.25),
                ("Medicago",0.20),
                ("Bayer Canada",0.20),
                ("Providence Healthcare",0.15),
                ("McKesson Canada",0.20)
            ]
        },
        "green_energy_sustainability": {
            "France": [
                ("EDF Renewables",0.22),
                ("Engie Green",0.20),
                ("TotalEnergies Renewables",0.18),
                ("Akuo Energy",0.20),
                ("Schneider Electric",0.20)
            ],
            "Germany": [
                ("Siemens Gamesa",0.25),
                ("Enercon",0.20),
                ("Vattenfall Europe",0.20),
                ("EnBW",0.20),
                ("Nordex",0.15)
            ],
            "Canada": [
                ("Brookfield Renewable",0.25),
                ("Hydro-Quebec",0.25),
                ("Innergex",0.20),
                ("Boralex",0.15),
                ("Northland Power",0.15)
            ]
        }
    })

    project_templates.setdefault("tech", {}).setdefault("manager", []).append(
        "Piloted an AI driven product discovery roadmap for {product}"
    )
    project_templates.setdefault("tech", {}).setdefault("director", []).append(
        "Directed data platform strategy supporting {dept} and {product}"
    )
    project_templates.update({
        "healthcare_life_sciences": {
            "junior": [
                "Coordinated patient data collection for a {scope} clinical study",
                "Assisted lab teams to validate {product} protocols"
            ],
            "mid": [
                "Implemented quality controls for {focus} medical devices",
                "Streamlined regulatory documentation for {product} launch"
            ],
            "senior": [
                "Led cross site deployment of {system} storage solution",
                "Managed partnerships with {dept} to accelerate trial approval"
            ],
            "manager": [
                "Supervised multi country pharmacovigilance program on {product}",
                "Coordinated digital health portfolio for {dept}"
            ]
        },
        "green_energy_sustainability": {
            "junior": [
                "Analyzed energy usage of {scope} facilities and suggested {focus} savings",
                "Supported solar farm maintenance team using {system} dashboards"
            ],
            "mid": [
                "Optimized wind farm operations with {data} insights",
                "Managed lifecycle assessment for {product} portfolio"
            ],
            "senior": [
                "Led grid integration of {system} storage solution",
                "Coordinated carbon reduction roadmap for {dept}"
            ],
            "manager": [
                "Directed sustainability office to deliver {focus} objectives",
                "Oversaw green investment program for {product}"
            ]
        }
    })

    SKILLS_BY_INDUSTRY.update({
        "healthcare_life_sciences": [
            "Clinical Trials","Regulatory","GMP","Quality Assurance","Biostatistics",
            "MedTech","Pharmacovigilance","Healthcare Data","Stakeholder Management","Medical Writing"
        ],
        "green_energy_sustainability": [
            "Renewable Energy","Energy Modelling","Life Cycle Assessment","Carbon Accounting",
            "Smart Grids","Environmental Impact","Project Finance","Public Policy","Hydrogen",
            "Sustainable Design"
        ]
    })


_extend_sector_reference()
