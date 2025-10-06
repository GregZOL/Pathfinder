#!/usr/bin/env python3
# assemble.py
# ============================================================
# Fusionne tous les CSV (persons, education, experiences, skills,
# certifications, languages, projects) en UN SEUL CSV dénormalisé.
#
# Par défaut, chaque ligne représente une personne, et les colonnes
# "educations", "experiences", "skills", "certifications", "languages",
# "projects" contiennent des LISTES sérialisées en JSON.
#
# Usage:
#   python assemble.py --in ./out --out ./out/database.csv
#
# Options:
#   --flat  -> ajoute en plus des colonnes "flat_*" (chaînes compactes)
#              pour compatibilité avec Excel (pipe-separated).
# ============================================================

import csv
import json
from pathlib import Path
from typing import Dict, List, Any, Tuple
import argparse

# ---------- Helpers I/O ----------

def _load_csv(path: Path) -> List[Dict[str, Any]]:
    """Charge un CSV en mémoire sous forme de liste de dicts."""
    with path.open("r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        return list(reader)

def _write_csv(path: Path, rows: List[Dict[str, Any]], fieldnames: List[str]) -> None:
    """Écrit un CSV (UTF-8) avec les colonnes passées."""
    with path.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        for r in rows:
            w.writerow(r)

# ---------- Normalisation / tri ----------

def _parse_date_iso(s: str) -> Tuple[int,int,int]:
    """Parse YYYY-MM-DD -> (YYYY,MM,DD), renvoie (0,0,0) si vide/invalide."""
    if not s:
        return (0,0,0)
    try:
        y, m, d = s.split("-")
        return (int(y), int(m), int(d))
    except Exception:
        return (0,0,0)

def _sort_education(rows: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """Tri des formations par start_date croissant puis end_date."""
    return sorted(
        rows,
        key=lambda r: (_parse_date_iso(r.get("start_date","")), _parse_date_iso(r.get("end_date","")))
    )

def _sort_experiences(rows: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """Tri des expériences par start_date croissant (end_date vide en dernier)."""
    def end_key(s: str) -> Tuple[int,int,int]:
        # end_date vide -> (9999,12,31) pour passer à la fin
        return (9999,12,31) if not s else _parse_date_iso(s)
    return sorted(
        rows,
        key=lambda r: (_parse_date_iso(r.get("start_date","")), end_key(r.get("end_date","")))
    )

# ---------- Assemblage ----------

def assemble_single(in_dir: Path, out_csv: Path, add_flat: bool=False) -> None:
    """
    Fait la jointure par person_id et produit un CSV unique.
    - add_flat=True : ajoute des colonnes "flat_*" avec des chaînes lisibles (pipe-separated).
    """
    # 1) Chargement des tables
    persons        = _load_csv(in_dir / "persons.csv")
    education      = _load_csv(in_dir / "education.csv")
    experiences    = _load_csv(in_dir / "experiences.csv")
    skills         = _load_csv(in_dir / "skills.csv")
    certifs        = _load_csv(in_dir / "certifications.csv")
    languages      = _load_csv(in_dir / "languages.csv")
    projects       = _load_csv(in_dir / "projects.csv")

    # 2) Index par person_id
    def _idx(rows: List[Dict[str, Any]], key: str="person_id") -> Dict[str, List[Dict[str, Any]]]:
        d: Dict[str, List[Dict[str, Any]]] = {}
        for r in rows:
            d.setdefault(str(r.get(key)), []).append(r)
        return d

    edu_by_pid   = _idx(education)
    exp_by_pid   = _idx(experiences)
    skill_by_pid = _idx(skills)
    cert_by_pid  = _idx(certifs)
    lang_by_pid  = _idx(languages)
    proj_by_pid  = _idx(projects)

    # 3) Construction des lignes finales
    out_rows: List[Dict[str, Any]] = []
    for p in persons:
        pid = str(p["person_id"])

        # Éducations
        edus = _sort_education(edu_by_pid.get(pid, []))
        # drop keys redondants + cast types
        edus_clean = [{
            "school": e["school"],
            "degree": e["degree"],
            "start_date": e["start_date"],
            "end_date": e["end_date"],
            "city": e["city"],
            "region": e.get("region",""),
            "country": e["country"]
        } for e in edus]

        # Expériences
        exps = _sort_experiences(exp_by_pid.get(pid, []))
        exps_clean = [{
            "company": e["company"],
            "title": e["title"],
            "industry": e["industry"],
            "start_date": e["start_date"],
            "end_date": e["end_date"],          # "" si poste courant
            "role_type": e["role_type"],
            "city": e["city"],
            "region": e.get("region",""),
            "country": e["country"],
            "duration_months": int(e.get("duration_months", "0") or 0)
        } for e in exps]

        # Skills / Certifs / Langues / Projets
        skills_list = [s["skill"] for s in skill_by_pid.get(pid, [])]
        certs_list  = [c["certification"] for c in cert_by_pid.get(pid, [])]
        langs_list  = [{"language": l["language"], "level": l["level"]} for l in lang_by_pid.get(pid, [])]
        projs_list  = [pr["project"] for pr in proj_by_pid.get(pid, [])]

        # Base "person"
        row = {
            "person_id": p["person_id"],
            "full_name": p["full_name"],
            "headline": p["headline"],
            "current_company": p["current_company"],
            "current_title": p["current_title"],
            "industry": p["industry"],
            "city": p["city"],
            "region": p.get("region",""),
            "country": p["country"],
            "email": p["email"],
            "linkedin_url": p["linkedin_url"],
            "relocated_after_studies": int(p.get("relocated_after_studies", "0") or 0),

            # Champs combinés (JSON string)
            "educations": json.dumps(edus_clean, ensure_ascii=False),
            "experiences": json.dumps(exps_clean, ensure_ascii=False),
            "skills": json.dumps(sorted(set(skills_list)), ensure_ascii=False),
            "certifications": json.dumps(sorted(set(certs_list)), ensure_ascii=False),
            "languages": json.dumps(langs_list, ensure_ascii=False),
            "projects": json.dumps(projs_list, ensure_ascii=False),
        }

        # Option: colonnes “flat_*” (lisibles dans Excel sans JSON)
        if add_flat:
            # NB: on écrase les pipes '|' internes si besoin (par sûreté)
            def flat_join(items: List[str]) -> str:
                return "|".join(i.replace("|","/") for i in items)

            row.update({
                "flat_skills": flat_join(sorted(set(skills_list))),
                "flat_certifications": flat_join(sorted(set(certs_list))),
                "flat_languages": flat_join([f"{d['language']}({d['level']})" for d in langs_list]),
                "flat_projects": flat_join(projs_list),
                # Education & Expériences -> résumé court
                "flat_education": flat_join([f"{e['degree']}@{e['school']}" for e in edus_clean]),
                "flat_experiences": flat_join([f"{e['title']}@{e['company']}" for e in exps_clean]),
            })

        out_rows.append(row)

    # 4) Ordre des colonnes (person first, puis combinés)
    base_cols = [
        "person_id","full_name","headline","current_company","current_title",
        "industry","city","region","country","email","linkedin_url","relocated_after_studies",
        "educations","experiences","skills","certifications","languages","projects"
    ]
    if add_flat:
        base_cols += ["flat_education","flat_experiences","flat_skills","flat_certifications","flat_languages","flat_projects"]

    _write_csv(out_csv, out_rows, base_cols)

# ---------- CLI ----------

def main():
    ap = argparse.ArgumentParser(description="Assemble mock-linkedin CSVs into a single denormalized database.csv")
    ap.add_argument("--in", dest="in_dir", default="./out", help="Dossier contenant les CSV intermédiaires (par défaut: ./out)")
    ap.add_argument("--out", dest="out_csv", default="./out/database.csv", help="Chemin du CSV final (par défaut: ./out/database.csv)")
    ap.add_argument("--flat", action="store_true", help="Ajoute des colonnes lisibles (pipe-separated) en plus des JSON")
    args = ap.parse_args()

    in_dir = Path(args.in_dir)
    out_csv = Path(args.out_csv)
    out_csv.parent.mkdir(parents=True, exist_ok=True)

    # Vérif existence des fichiers nécessaires
    required = ["persons.csv","education.csv","experiences.csv","skills.csv","certifications.csv","languages.csv","projects.csv"]
    missing = [name for name in required if not (in_dir / name).exists()]
    if missing:
        raise SystemExit(f"Fichiers manquants dans {in_dir}: {', '.join(missing)}. Lance d'abord `python generator.py ...`")

    assemble_single(in_dir, out_csv, add_flat=args.flat)
    print(f"✅ Fusion terminée -> {out_csv}")

if __name__ == "__main__":
    main()
