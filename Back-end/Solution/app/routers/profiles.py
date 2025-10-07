from __future__ import annotations

from typing import List, Any, Dict
from fastapi import APIRouter, HTTPException, UploadFile, File
from ..schemas.profiles import LinkedInProfileIn, Experience, Education, Language
from ..dependencies import get_profiles_repo, get_indexing_service


router = APIRouter()


@router.post("/ingest")
def ingest_profiles(items: List[LinkedInProfileIn]) -> dict:
    """
    But / Utilité :
        Ingère un lot de profils LinkedIn pseudonymisés (JSON) dans le dépôt et met à jour l'index si nécessaire.

    Conditions d'utilisation (préconditions) :
        `items` doit contenir au moins un profil avec `profile_id` unique.

    Entrées :
        items (List[LinkedInProfileIn]) : profils à enregistrer.

    Sorties :
        dict : statistiques d'ingestion (insérés, mis à jour).

    Effets de bord :
        Ecrit `profiles.jsonl` sous DATA_DIR; pas de (re)index automatique.

    Exceptions :
        HTTPException(400) si liste vide.
    """
    if not items:
        raise HTTPException(status_code=400, detail="Aucun profil fourni")
    repo = get_profiles_repo()
    stats = repo.ingest(items)
    return {"status": "ok", **stats}


@router.post("/reindex")
def reindex() -> dict:
    """
    But / Utilité :
        Reconstruit tous les index de similarité à partir des profils en base.

    Conditions d'utilisation (préconditions) :
        Au moins un profil doit exister.

    Entrées :
        None

    Sorties :
        dict : info succincte (nb vecteurs/vues).

    Effets de bord :
        Ecrit les fichiers d'index sous DATA_DIR/index.

    Exceptions :
        HTTPException(404) si pas de profils disponibles.
    """
    repo = get_profiles_repo()
    svc = get_indexing_service()
    profiles = repo.load_all()
    if not profiles:
        raise HTTPException(status_code=404, detail="Aucun profil à indexer")
    info = svc.rebuild_all(profiles)
    return {"status": "ok", **info}


@router.post("/ingest_csv")
async def ingest_csv(file: UploadFile = File(...)) -> dict:
    """
    But / Utilité :
        Ingestion directe d'un `database.csv` issu de assemble.py (avec champs JSON: educations, experiences, skills, languages, projects).

    Conditions d'utilisation (préconditions) :
        Le CSV doit contenir au minimum les colonnes: person_id, headline, educations, experiences, skills, languages, industry, city, region, country.

    Entrées :
        file (UploadFile): CSV uploadé (UTF-8).

    Sorties :
        dict: stats d'ingestion.

    Effets de bord :
        Ecrit dans le repo de profils.

    Exceptions :
        HTTPException(400) si parsing impossible.
    """
    import csv, json, io

    content = await file.read()
    try:
        text = content.decode("utf-8")
        reader = csv.DictReader(io.StringIO(text))
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"CSV invalide: {e}")

    items: List[LinkedInProfileIn] = []
    for row in reader:
        pid = str(row.get("person_id") or "").strip()
        if not pid:
            continue
        # Parse JSON columns if present
        def parse_json_list(s: str, default: Any) -> Any:
            try:
                return json.loads(s) if s else default
            except Exception:
                return default

        edus_raw = parse_json_list(row.get("educations", ""), [])
        exps_raw = parse_json_list(row.get("experiences", ""), [])
        skills_raw = parse_json_list(row.get("skills", ""), [])
        langs_raw = parse_json_list(row.get("languages", ""), [])

        # Build structured lists
        edus: List[Education] = [
            Education(
                school=e.get("school"),
                degree=e.get("degree"),
                degree_type=e.get("degree_type"),
                start_date=e.get("start_date"),
                end_date=e.get("end_date"),
                city=e.get("city"),
                region=e.get("region"),
                country=e.get("country"),
            )
            for e in edus_raw
        ]
        exps: List[Experience] = [
            Experience(
                company=e.get("company"),
                title=e.get("title"),
                industry=e.get("industry"),
                start_date=e.get("start_date"),
                end_date=e.get("end_date"),
                role_type=e.get("role_type"),
                city=e.get("city"),
                region=e.get("region"),
                country=e.get("country"),
                duration_months=e.get("duration_months"),
                description=e.get("description"),
            )
            for e in exps_raw
        ]
        langs: List[Language] = [Language(language=l.get("language"), level=l.get("level")) for l in langs_raw]

        industries = []
        if row.get("industry"):
            industries.append(row["industry"]) 

        item = LinkedInProfileIn(
            profile_id=pid,
            headline=row.get("headline"),
            summary=None,
            experiences=exps,
            skills=skills_raw if isinstance(skills_raw, list) else [],
            education=edus,
            industries=industries,
            languages=langs,
            location_region=row.get("region") or None,
        )
        items.append(item)

    if not items:
        raise HTTPException(status_code=400, detail="Aucun profil valide dans le CSV")
    repo = get_profiles_repo()
    stats = repo.ingest(items)
    return {"status": "ok", **stats}
