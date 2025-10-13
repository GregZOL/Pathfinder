# generator.py
"""Script principal qui fabrique un jeu de données fictif façon « profil professionnel ».

Objectif pédagogique : garder un style clair et expliquer les étapes clés
sans noyer le lecteur dans des détails évidents.
"""

import csv
import random
from collections import defaultdict
from datetime import date
from pathlib import Path
from typing import Dict, Iterable, List

# Ces constantes/alias viennent des modules du projet.
from config import (
    CLI_DESC as DESCRIPTION_CLI,
    DEFAULT_N as NOMBRE_PAR_DEFAUT,
    DEFAULT_OUT_DIR as DOSSIER_SORTIE_PAR_DEFAUT,
    PROJECTS_PER_PERSON_CHOICES as NOMBRE_PROJETS_POSSIBLES,
    SEED as GRAINE_DEFAUT,
)
from dictionaries import FIRST_NAMES, LAST_NAMES
from parts.certifications import pick_certifications
from parts.education import build_education
from parts.emails import make_email
from parts.experiences import build_experiences
from parts.languages import pick_languages
from parts.mbti import pick_mbti_profile
from parts.projects import level_from_months, sample_projects
from parts.skills import pick_skills
from utils.bridges import INDUSTRIES as SECTEURS_DISPONIBLES, SCHOOLS_BY_INDUSTRY
from utils.core import pick_french_city, slugify_ascii


def _choisir_lieu_etudes(secteur: str) -> Dict[str, str]:
    """Choisit une ville/pays « plausibles » pour les études selon le secteur.

    - Si on connaît des écoles pour ce secteur, on en déduit un lieu typique.
    - Sinon, on tombe par défaut sur une ville française aléatoire.
    """

    ecoles_du_secteur = SCHOOLS_BY_INDUSTRY.get(secteur, [])
    if not ecoles_du_secteur:
        ville, region, pays = pick_french_city()
        return {"ville": ville, "pays": pays}

    # On déduplique les (ville, pays) puis on choisit au hasard.
    lieux_uniques = {(ville, pays) for _nom, ville, pays in ecoles_du_secteur}
    ville, pays = random.choice(list(lieux_uniques))
    return {"ville": ville, "pays": pays}


def _calculer_total_mois(experiences: Iterable[Dict[str, str]]) -> int:
    """Additionne la durée totale d'expérience en mois.

    - Si l'expérience est terminée (end_date), on calcule la différence.
    - Sinon (mission en cours), on lit directement « duration_months ».
    """

    total = 0
    for experience in experiences:
        if experience["end_date"]:
            debut_annee, debut_mois, _ = map(int, experience["start_date"].split("-"))
            fin_annee, fin_mois, _ = map(int, experience["end_date"].split("-"))
            total += (fin_annee - debut_annee) * 12 + (fin_mois - debut_mois)
        else:
            total += experience["duration_months"]
    return total


def _retrouver_poste_courant(experiences: List[Dict[str, str]]) -> Dict[str, str]:
    """Détermine le « poste actuel ».

    - Priorité à la dernière expérience sans date de fin.
    - À défaut, on prend la dernière expérience terminée.
    - Si aucune, on renvoie des champs vides.
    """

    # Parcours à l'envers pour prendre la plus récente d'abord
    for experience in reversed(experiences):
        if not experience["end_date"]:
            return {
                "entreprise": experience["company"],
                "poste": experience["title"],
                "ville": experience["city"],
                "region": experience.get("region", ""),
                "pays": experience["country"],
            }

    # Aucune mission ouverte : on récupère la dernière mission fermée si elle existe.
    if experiences:
        derniere = experiences[-1]
        return {
            "entreprise": derniere["company"],
            "poste": derniere["title"],
            "ville": derniere["city"],
            "region": derniere.get("region", ""),
            "pays": derniere["country"],
        }

    return {"entreprise": "", "poste": "", "ville": "", "region": "", "pays": ""}


def _comment_ecrire_csv(dossier_sortie: Path, nom: str, lignes: List[Dict[str, str]], champs: List[str]) -> str:
    """Écrit une liste de dictionnaires en CSV et renvoie le chemin du fichier.

    Retourne une chaîne vide si « lignes » est vide (rien à écrire).
    """

    if not lignes:
        return ""

    chemin_fichier = dossier_sortie / f"{nom}.csv"
    with chemin_fichier.open("w", newline="", encoding="utf-8") as flux:
        redacteur = csv.DictWriter(flux, fieldnames=champs)
        redacteur.writeheader()  # en-tête : l'ordre des colonnes vient de « champs »
        for ligne in lignes:
            redacteur.writerow(ligne)
    return str(chemin_fichier)


def generate(
    nombre_profils: int = NOMBRE_PAR_DEFAUT,
    graine_aleatoire: int = GRAINE_DEFAUT,
    dossier_sortie: str = DOSSIER_SORTIE_PAR_DEFAUT,
    *,
    min_exp_months: int = None,
):
    """Fabrique N profils et retourne les chemins des CSV générés.

    Paramètres clés :
    - « graine_aleatoire » fige le hasard pour des résultats reproductibles.
    - « dossier_sortie » est créé s'il n'existe pas.
    """

    random.seed(graine_aleatoire)  # reproductibilité des tirages aléatoires

    # Conteneurs pour accumuler toutes les lignes des différents fichiers CSV
    personnes = []
    formations = []
    experiences = []
    lignes_competences = []
    lignes_certifications = []
    lignes_langues = []
    lignes_projets = []

    # min_experience_months (int): cible d'expérience cumulée; défaut config MIN_TOTAL_EXPERIENCE_MONTHS
    from config import MIN_TOTAL_EXPERIENCE_MONTHS as CFG_MIN_EXP
    min_experience_months = int(min_exp_months or CFG_MIN_EXP)

    for identifiant in range(1, nombre_profils + 1):
        # 1) Identité de base
        prenom = random.choice(FIRST_NAMES)
        nom = random.choice(LAST_NAMES)
        nom_complet = f"{prenom} {nom}"
        secteur = random.choice(SECTEURS_DISPONIBLES)

        # 2) Point d'ancrage géographique (pour les études)
        lieu_etudes = _choisir_lieu_etudes(secteur)
        ville_reference = lieu_etudes["ville"]
        pays_reference = lieu_etudes["pays"]

        # 3) Profil MBTI cohérent avec le secteur
        profil_mbti = pick_mbti_profile(secteur)

        # 4) Génération du parcours scolaire
        parcours_etudes = build_education(identifiant, secteur, ville_reference, pays_reference)
        formations.extend(parcours_etudes)

        # Sert à positionner la chronologie des expériences après les études
        if parcours_etudes:
            derniere_fin = max(date.fromisoformat(item["end_date"]) for item in parcours_etudes)
            # On réutilise la première ville/pays d'étude comme lieu « d'origine »
            ville_reference = parcours_etudes[0].get("city", ville_reference)
            pays_reference = parcours_etudes[0].get("country", pays_reference)
        else:
            # Par défaut : été de l'année courante (début de carrière)
            derniere_fin = date.today().replace(month=7, day=1)

        # 5) Mobilité : probabilité et intensité (influence le lieu des expériences)
        veut_relocation = random.random() < 0.40
        degre_mobilite = 0.25 + random.random() * 0.25  # base 25–50%
        if veut_relocation:
            degre_mobilite = min(0.85, degre_mobilite + 0.20)  # boost si prêt à bouger

        # 6) Génération des expériences pro, après les études
        parcours_experiences = build_experiences(
            identifiant,
            secteur,
            start_after_date=derniere_fin,
            home_city=ville_reference,
            home_country=pays_reference,
            mobility_level=degre_mobilite,
            relocate=veut_relocation,
            min_total_experience_months=min_experience_months,
        )
        experiences.extend(parcours_experiences)

        # 7) Résumé « poste actuel » et expérience totale
        resume_poste = _retrouver_poste_courant(parcours_experiences)
        total_mois = _calculer_total_mois(parcours_experiences)

        # 8) Ville de résidence : poste courant prioritaire, sinon référence
        if resume_poste["pays"]:
            ville_residence = resume_poste["ville"] or ville_reference
            region_residence = resume_poste["region"] or ""
            pays_residence = resume_poste["pays"]
        else:
            ville_residence = ville_reference or pick_french_city()[0]
            region_residence = ""
            pays_residence = pays_reference or "France"

        # 9) Coordonnées et identité en ligne
        email = make_email(prenom, nom, company=resume_poste["entreprise"])
        identifiant_url = slugify_ascii(nom_complet)
        url_linkedin = f"https://www.linkedin.com/in/{identifiant_url}-{identifiant:04d}"

        # 10) Ligne principale du fichier persons.csv
        personnes.append(
            {
                "person_id": identifiant,
                "full_name": nom_complet,
                "headline": f"{resume_poste['poste'] or 'Professional'} @ {resume_poste['entreprise'] or 'Freelance'}",
                "current_company": resume_poste["entreprise"],
                "current_title": resume_poste["poste"],
                "industry": secteur,
                "city": ville_residence,
                "region": region_residence,
                "country": pays_residence,
                "email": email,
                "linkedin_url": url_linkedin,
                "relocated_after_studies": int(veut_relocation),  # 0/1 pour CSV
                "mbti_type": profil_mbti["mbti_type"],
                "mbti_label": profil_mbti["mbti_label"],
            }
        )

        # 11) Tables associées : compétences, certifs, langues, projets
        for competence in pick_skills(secteur):
            lignes_competences.append({"person_id": identifiant, "skill": competence})

        for certificat in pick_certifications(secteur):
            lignes_certifications.append({"person_id": identifiant, "certification": certificat})

        # Astuce : si relocalisé, on suppose des langues alignées avec le pays d'accueil
        pays_langues = resume_poste["pays"] if veut_relocation else pays_reference
        for langue, niveau in pick_languages(country_hint=pays_langues):
            lignes_langues.append({"person_id": identifiant, "language": langue, "level": niveau})

        # Le niveau des projets dépend des mois d'expérience cumulés
        niveau_projet = level_from_months(total_mois)
        nb_projets = random.choice(NOMBRE_PROJETS_POSSIBLES)
        for projet in sample_projects(secteur, niveau_projet, n=nb_projets):
            lignes_projets.append({"person_id": identifiant, "project": projet})

    # Création du dossier de sortie au besoin
    dossier_sortie_path = Path(dossier_sortie)
    dossier_sortie_path.mkdir(parents=True, exist_ok=True)

    # Écriture des CSV « atomiques »
    resultats = {
        "persons": _comment_ecrire_csv(dossier_sortie_path, "persons", personnes, list(personnes[0].keys()) if personnes else []),
        "education": _comment_ecrire_csv(dossier_sortie_path, "education", formations, list(formations[0].keys()) if formations else []),
        "experiences": _comment_ecrire_csv(dossier_sortie_path, "experiences", experiences, list(experiences[0].keys()) if experiences else []),
        "skills": _comment_ecrire_csv(dossier_sortie_path, "skills", lignes_competences, ["person_id", "skill"]),
        "certifications": _comment_ecrire_csv(dossier_sortie_path, "certifications", lignes_certifications, ["person_id", "certification"]),
        "languages": _comment_ecrire_csv(dossier_sortie_path, "languages", lignes_langues, ["person_id", "language", "level"]),
        "projects": _comment_ecrire_csv(dossier_sortie_path, "projects", lignes_projets, ["person_id", "project"]),
    }

    # Préparation de vues « synthèse » utiles pour l'analyse
    compteur_formations = defaultdict(int)
    formations_par_personne = defaultdict(list)
    for formation in formations:
        compteur_formations[formation["person_id"]] += 1
        formations_par_personne[formation["person_id"]].append(formation)

    compteur_experiences = defaultdict(int)
    experiences_par_personne = defaultdict(list)
    for experience in experiences:
        compteur_experiences[experience["person_id"]] += 1
        experiences_par_personne[experience["person_id"]].append(experience)

    # Index du poste actif par personne (si en cours)
    poste_actif = {}
    for experience in experiences:
        if not experience["end_date"]:
            poste_actif[experience["person_id"]] = (
                experience["company"],
                experience["title"],
                experience["city"],
                experience["country"],
            )

    # Agrégations par personne pour export « joined/combined »
    competences_par_personne = defaultdict(set)
    for ligne in lignes_competences:
        competences_par_personne[ligne["person_id"]].add(ligne["skill"])

    certifications_par_personne = defaultdict(set)
    for ligne in lignes_certifications:
        certifications_par_personne[ligne["person_id"]].add(ligne["certification"])

    langues_par_personne = defaultdict(list)
    for ligne in lignes_langues:
        langues_par_personne[ligne["person_id"]].append(ligne)

    projets_par_personne = defaultdict(list)
    for ligne in lignes_projets:
        projets_par_personne[ligne["person_id"]].append(ligne["project"])

    # Petites fonctions de formatting « lisible par humain »
    def formater_educations(entries: List[Dict[str, str]]) -> str:
        morceaux = []
        for item in entries:
            morceaux.append(
                f"{item.get('school','')} [{item.get('degree','')}] "
                f"({item.get('start_date','')} -> {item.get('end_date','') or 'En cours'}) "
                f"@ {item.get('city','')}, {item.get('country','')}"
            )
        return " || ".join(morceaux)

    def formater_experiences(entries: List[Dict[str, str]]) -> str:
        morceaux = []
        for item in entries:
            morceaux.append(
                f"{item.get('title','')} chez {item.get('company','')} "
                f"({item.get('start_date','')} -> {item.get('end_date','') or 'En cours'}) "
                f"[{item.get('city','')}, {item.get('country','')}]"
            )
        return " || ".join(morceaux)

    # Table « joined » : résumé compact par personne
    resume = []
    # Table « combined » : toutes les infos sur une seule ligne par personne
    combined_rows = []
    for fiche in personnes:
        identifiant = fiche["person_id"]
        compagnie, titre, ville_courante, pays_courant = poste_actif.get(
            identifiant,
            (
                fiche["current_company"],
                fiche["current_title"],
                fiche["city"],
                fiche["country"],
            ),
        )

        resume.append(
            {
                "person_id": identifiant,
                "full_name": fiche["full_name"],
                "industry": fiche["industry"],
                "city": fiche["city"],
                "country": fiche["country"],
                "current_company": compagnie,
                "current_title": titre,
                "current_city": ville_courante,
                "current_country": pays_courant,
                "relocated_after_studies": fiche["relocated_after_studies"],
                "edu_count": compteur_formations[identifiant],
                "exp_count": compteur_experiences[identifiant],
                "skills": "|".join(sorted(competences_par_personne[identifiant])),
                "mbti_type": fiche["mbti_type"],
                "mbti_label": fiche["mbti_label"],
            }
        )

        resume_educ = formations_par_personne[identifiant]
        resume_exp = experiences_par_personne[identifiant]
        combined_rows.append(
            {
                "person_id": identifiant,
                "full_name": fiche["full_name"],
                "headline": fiche["headline"],
                "current_company": fiche["current_company"],
                "current_title": fiche["current_title"],
                "industry": fiche["industry"],
                "city": fiche["city"],
                "region": fiche.get("region", ""),
                "country": fiche["country"],
                "email": fiche["email"],
                "linkedin_url": fiche["linkedin_url"],
                "relocated_after_studies": fiche["relocated_after_studies"],
                "mbti_type": fiche["mbti_type"],
                "mbti_label": fiche["mbti_label"],
                "education_detail": formater_educations(resume_educ),
                "experience_detail": formater_experiences(resume_exp),
                "skills": "|".join(sorted(competences_par_personne[identifiant])),
                "certifications": "|".join(sorted(certifications_par_personne[identifiant])),
                "languages": "|".join(
                    f"{entry['language']}({entry['level']})" for entry in langues_par_personne[identifiant]
                ),
                "projects": "|".join(projets_par_personne[identifiant]),
            }
        )

    # Exports de synthèse
    resultats["joined"] = _comment_ecrire_csv(
        dossier_sortie_path,
        "joined",
        resume,
        list(resume[0].keys()) if resume else [],
    )

    resultats["combined"] = _comment_ecrire_csv(
        dossier_sortie_path,
        "all_in_one",
        combined_rows,
        list(combined_rows[0].keys()) if combined_rows else [],
    )

    # Export JSONL aligné au schéma LinkedInProfileIn (Solution)
    import json
    jsonl_path = dossier_sortie_path / "profiles.jsonl"
    with jsonl_path.open("w", encoding="utf-8") as jf:
        # Indexer les lignes par personne pour rassembler les éléments
        skills_by_pid = defaultdict(list)
        for l in lignes_competences:
            skills_by_pid[l["person_id"]].append(l["skill"])

        langs_by_pid = defaultdict(list)
        for l in lignes_langues:
            langs_by_pid[l["person_id"]].append({"language": l["language"], "level": l["level"]})

        edu_by_pid = defaultdict(list)
        for e in formations:
            edu_by_pid[e["person_id"]].append({
                "school": e["school"],
                "degree": e["degree"],
                "degree_type": e.get("degree_type", ""),
                "start_date": e["start_date"],
                "end_date": e["end_date"],
                "city": e["city"],
                "region": e.get("region", ""),
                "country": e["country"],
            })

        exp_by_pid = defaultdict(list)
        for e in experiences:
            # description synthétique
            desc = f"{e['title']} @ {e['company']} — {e['city']}, {e['country']} ({e['duration_months']} mois)"
            exp_by_pid[e["person_id"]].append({
                "company": e["company"],
                "title": e["title"],
                "industry": e.get("industry", ""),
                "start_date": e["start_date"],
                "end_date": e["end_date"],
                "role_type": e.get("role_type", ""),
                "city": e["city"],
                "region": e.get("region", ""),
                "country": e["country"],
                "duration_months": int(e.get("duration_months", 0) or 0),
                "description": desc,
            })

        for fiche in personnes:
            pid = fiche["person_id"]
            industries = [fiche["industry"]]
            # Optionnel: dédupliquer si expériences ont d'autres industries
            industries = sorted(list({*industries, *(e.get("industry", "") for e in exp_by_pid.get(pid, []))} - {""}))

            obj = {
                "profile_id": str(pid),
                "headline": fiche.get("headline", ""),
                "summary": None,
                "experiences": exp_by_pid.get(pid, []),
                "skills": sorted(set(skills_by_pid.get(pid, []))),
                "education": edu_by_pid.get(pid, []),
                "industries": industries,
                "languages": langs_by_pid.get(pid, []),
                "location_region": fiche.get("region", ""),
            }
            jf.write(json.dumps(obj, ensure_ascii=False) + "\n")
    resultats["profiles_jsonl"] = str(jsonl_path)

    return resultats


if __name__ == "__main__":
    import argparse
    import json

    # Interface en ligne de commande : options classiques -n/--num, --seed, --out
    parser = argparse.ArgumentParser(description=DESCRIPTION_CLI)
    parser.add_argument("-n", "--num", type=int, default=NOMBRE_PAR_DEFAUT)
    parser.add_argument("--seed", type=int, default=GRAINE_DEFAUT)
    parser.add_argument("--out", type=str, default=DOSSIER_SORTIE_PAR_DEFAUT)
    parser.add_argument("--min-exp-months", type=int, default=None, help="Cible de mois d'expérience cumulés (ex: 24 pour early-career)")

    arguments = parser.parse_args()

    # Lancement de la génération et impression des chemins produits en JSON
    chemins = generate(
        nombre_profils=arguments.num,
        graine_aleatoire=arguments.seed,
        dossier_sortie=arguments.out,
        min_exp_months=arguments.min_exp_months,
    )

    print(json.dumps(chemins, ensure_ascii=False))
