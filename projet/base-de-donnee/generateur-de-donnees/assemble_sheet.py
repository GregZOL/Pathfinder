#!/usr/bin/env python3
# assemble_sheets.py
# ============================================================
# Version "Google Sheets friendly" :
# - Une ligne = 1 personne
# - Colonnes fixes pour Education (Edu1_*, Edu2_*, ...) et Expériences (Exp1_*, Exp2_*, ...)
# - Le reste (skills, certifications, languages, projects) est compacté en texte (pipe-separated)
#
# Usage :
#   python assemble_sheets.py --in ./out --out ./out/database_sheets.csv \
#     --max-edu 4 --max-exp 8
#
# Notes import Google Sheets :
#   - Ouvrir Google Sheets > Fichier > Importer > Télécharger > choisir le CSV
#   - Séparateur automatique (virgule). Encodage UTF-8.
# ============================================================

import csv
from pathlib import Path
from typing import Dict, List, Any, Tuple
import argparse

# ---------- Helpers I/O ----------

def _load_csv(path: Path) -> List[Dict[str, Any]]:
    with path.open("r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        return list(reader)

def _write_csv(path: Path, rows: List[Dict[str, Any]], fieldnames: List[str]) -> None:
    with path.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        for r in rows:
            w.writerow(r)

# ---------- Tri & parsing dates ----------

def _parse_date_iso(s: str) -> Tuple[int,int,int]:
    if not s:
        return (0,0,0)
    try:
        y, m, d = s.split("-")
        return (int(y), int(m), int(d))
    except Exception:
        return (0,0,0)

def _sort_education(rows: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    # plus ancien -> plus récent (on tronquera ensuite du côté le plus récent si besoin)
    return sorted(rows, key=lambda r: (_parse_date_iso(r.get("start_date","")), _parse_date_iso(r.get("end_date",""))))

def _sort_experiences(rows: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    # on veut du plus récent au plus ancien pour l’affichage Exp1, Exp2, ...
    def end_key(s: str) -> Tuple[int,int,int]:
        # end_date vide -> très grand pour considérer “courant”
        return (9999,12,31) if not s else _parse_date_iso(s)
    # tri croissant par dates -> on inversera ensuite
    rows_sorted = sorted(rows, key=lambda r: (_parse_date_iso(r.get("start_date","")), end_key(r.get("end_date",""))))
    return list(reversed(rows_sorted))  # plus récent d’abord

# ---------- Colonnes dynamiques ----------

def _edu_headers(max_edu: int) -> List[str]:
    cols = []
    for i in range(1, max_edu+1):
        cols += [
            f"Edu{i}_School", f"Edu{i}_Degree", f"Edu{i}_Start", f"Edu{i}_End",
            f"Edu{i}_City", f"Edu{i}_Region", f"Edu{i}_Country"
        ]
    return cols

def _exp_headers(max_exp: int) -> List[str]:
    cols = []
    for i in range(1, max_exp+1):
        cols += [
            f"Exp{i}_Company", f"Exp{i}_Title", f"Exp{i}_Industry",
            f"Exp{i}_Start", f"Exp{i}_End", f"Exp{i}_Type",
            f"Exp{i}_City", f"Exp{i}_Region", f"Exp{i}_Country",
            f"Exp{i}_DurationMonths"
        ]
    return cols

# ---------- Aplatissement ----------

def _flatten_educations(edus_sorted: List[Dict[str, Any]], max_edu: int) -> Dict[str, Any]:
    """
    Remplit Edu1_*, Edu2_*... en prenant les formations les plus RÉCENTES en premier.
    """
    out: Dict[str, Any] = {}
    # On prend les plus récentes : la liste est du plus ancien au plus récent, on inverse
    recent_first = list(reversed(edus_sorted))[:max_edu]
    # pad si < max_edu
    while len(recent_first) < max_edu:
        recent_first.append({})
    for idx, e in enumerate(recent_first, start=1):
        out[f"Edu{idx}_School"]  = e.get("school","") if e else ""
        out[f"Edu{idx}_Degree"]  = e.get("degree","") if e else ""
        out[f"Edu{idx}_Start"]   = e.get("start_date","") if e else ""
        out[f"Edu{idx}_End"]     = e.get("end_date","") if e else ""
        out[f"Edu{idx}_City"]    = e.get("city","") if e else ""
        out[f"Edu{idx}_Region"]  = e.get("region","") if e else ""
        out[f"Edu{idx}_Country"] = e.get("country","") if e else ""
    return out

def _flatten_experiences(exps_sorted_desc: List[Dict[str, Any]], max_exp: int) -> Dict[str, Any]:
    """
    Remplit Exp1_* (poste le plus récent) puis Exp2_*, etc.
    """
    out: Dict[str, Any] = {}
    keep = exps_sorted_desc[:max_exp]
    while len(keep) < max_exp:
        keep.append({})
    for idx, e in enumerate(keep, start=1):
        out[f"Exp{idx}_Company"]         = e.get("company","") if e else ""
        out[f"Exp{idx}_Title"]           = e.get("title","") if e else ""
        out[f"Exp{idx}_Industry"]        = e.get("industry","") if e else ""
        out[f"Exp{idx}_Start"]           = e.get("start_date","") if e else ""
        out[f"Exp{idx}_End"]             = e.get("end_date","") if e else ""   # "" = poste courant
        out[f"Exp{idx}_Type"]            = e.get("role_type","") if e else ""
        out[f"Exp{idx}_City"]            = e.get("city","") if e else ""
        out[f"Exp{idx}_Region"]          = e.get("region","") if e else ""
        out[f"Exp{idx}_Country"]         = e.get("country","") if e else ""
        out[f"Exp{idx}_DurationMonths"]  = e.get("duration_months","") if e else ""
    return out

def assemble_sheets(in_dir: Path, out_csv: Path, max_edu: int, max_exp: int) -> None:
    # 1) Charger CSV intermédiaires
    persons     = _load_csv(in_dir / "persons.csv")
    education   = _load_csv(in_dir / "education.csv")
    experiences = _load_csv(in_dir / "experiences.csv")
    skills      = _load_csv(in_dir / "skills.csv")
    certifs     = _load_csv(in_dir / "certifications.csv")
    languages   = _load_csv(in_dir / "languages.csv")
    projects    = _load_csv(in_dir / "projects.csv")

    # 2) Index par person_id
    def _idx(rows: List[Dict[str, Any]], key: str="person_id") -> Dict[str, List[Dict[str, Any]]]:
        d: Dict[str, List[Dict[str, Any]]] = {}
        for r in rows:
            d.setdefault(str(r.get(key)), []).append(r)
        return d

    edu_by_pid = _idx(education)
    exp_by_pid = _idx(experiences)
    skl_by_pid = _idx(skills)
    ctf_by_pid = _idx(certifs)
    lng_by_pid = _idx(languages)
    prj_by_pid = _idx(projects)

    # 3) Entête des colonnes
    base_cols = [
        "person_id","full_name","headline","current_company","current_title",
        "industry","city","region","country","email","linkedin_url","relocated_after_studies",
        "education_count","experience_count"
    ]
    edu_cols = _edu_headers(max_edu)
    exp_cols = _exp_headers(max_exp)
    tail_cols = ["skills_list","certifications_list","languages_list","projects_list"]

    fieldnames = base_cols + edu_cols + exp_cols + tail_cols

    # 4) Génération des lignes
    out_rows: List[Dict[str, Any]] = []
    for p in persons:
        pid = str(p["person_id"])

        edus = _sort_education(edu_by_pid.get(pid, []))
        exps = _sort_experiences(exp_by_pid.get(pid, []))

        # Compacts lisibles par Google Sheets (une seule cellule)
        skills_list = "|".join(sorted({s["skill"] for s in skl_by_pid.get(pid, [])}))
        certs_list  = "|".join(sorted({c["certification"] for c in ctf_by_pid.get(pid, [])}))
        languages_list = "|".join([f"{l['language']}({l['level']})" for l in lng_by_pid.get(pid, [])])
        projects_list  = "|".join([pr["project"] for pr in prj_by_pid.get(pid, [])])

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
            "relocated_after_studies": int(p.get("relocated_after_studies","0") or 0),
            "education_count": len(edus),
            "experience_count": len(exps),
            "skills_list": skills_list,
            "certifications_list": certs_list,
            "languages_list": languages_list,
            "projects_list": projects_list,
        }

        row.update(_flatten_educations(edus, max_edu))
        row.update(_flatten_experiences(exps, max_exp))
        out_rows.append(row)

    # 5) Écriture CSV final
    out_csv.parent.mkdir(parents=True, exist_ok=True)
    _write_csv(out_csv, out_rows, fieldnames)
    print(f"✅ CSV Google Sheets prêt -> {out_csv}")
    print(f"ℹ️ Colonnes Education: {len(edu_cols)} | Colonnes Expériences: {len(exp_cols)} | Total colonnes: {len(fieldnames)}")

# ---------- CLI ----------

def main():
    ap = argparse.ArgumentParser(description="Assemble a wide, Google Sheets–friendly CSV with fixed columns for Education and Experiences.")
    ap.add_argument("--in",  dest="in_dir",  default="./out", help="Dossier des CSV intermédiaires (par défaut: ./out)")
    ap.add_argument("--out", dest="out_csv", default="./out/database_sheets.csv", help="Chemin du CSV final (par défaut: ./out/database_sheets.csv)")
    ap.add_argument("--max-edu", type=int, default=4, help="Nombre max de formations à exposer (colonnes fixes)")
    ap.add_argument("--max-exp", type=int, default=8, help="Nombre max d'expériences à exposer (colonnes fixes)")
    args = ap.parse_args()

    in_dir = Path(args.in_dir)
    out_csv = Path(args.out_csv)

    required = ["persons.csv","education.csv","experiences.csv","skills.csv","certifications.csv","languages.csv","projects.csv"]
    missing = [name for name in required if not (in_dir / name).exists()]
    if missing:
        raise SystemExit(f"Fichiers manquants dans {in_dir}: {', '.join(missing)}. Lance d'abord `python generator.py ...`")

    assemble_sheets(in_dir, out_csv, max_edu=args.max_edu, max_exp=args.max_exp)

if __name__ == "__main__":
    main()
