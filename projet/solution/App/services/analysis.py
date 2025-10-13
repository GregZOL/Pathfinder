from __future__ import annotations

import json
from functools import lru_cache
from typing import Dict, List

from fastapi import HTTPException

from app.utils.error_codes import ErrorCode as EC
from app.utils.error_handling import err
from app.utils.paths import profiles_data_dir


DATA_PATH = profiles_data_dir() / "profiles_sample.json"


@lru_cache(maxsize=1)
def load_reference_profiles() -> List[Dict]:
    try:
        raw = DATA_PATH.resolve().read_text(encoding="utf-8")
    except FileNotFoundError:
        raise HTTPException(status_code=500, detail=err(EC.ANALYSIS_NO_DATA, "Fichier de profils introuvable", hint=str(DATA_PATH)))
    try:
        data = json.loads(raw)
    except json.JSONDecodeError:
        raise HTTPException(status_code=500, detail=err(EC.ANALYSIS_NO_DATA, "Profil JSON mal formé", hint=str(DATA_PATH)))
    if not data:
        raise HTTPException(status_code=500, detail=err(EC.ANALYSIS_NO_DATA, "Aucun profil de référence disponible"))
    return data


def _score_profile(reference: Dict, keywords: set[str]) -> Dict:
    skills = {s.lower() for s in reference.get("skills", []) if isinstance(s, str)}
    industries = {s.lower() for s in reference.get("industries", []) if isinstance(s, str)}
    lang = {l.get("language", "").lower() for l in reference.get("languages", []) if isinstance(l, dict)}
    bag = skills | industries | lang
    matching = sorted(bag & keywords)
    score = 0.0
    if bag:
        score = round(len(matching) / len(bag), 3)
    return {
        "profile_id": reference.get("profile_id"),
        "headline": reference.get("headline"),
        "score": score,
        "matching_keywords": matching,
        "education": reference.get("education", []),
        "experiences": reference.get("experiences", []),
    }


def compare_profiles(mbti_code: str, interests: List[str], strengths: List[str]) -> Dict:
    if not mbti_code:
        raise HTTPException(status_code=400, detail=err(EC.ANALYSIS_BAD_INPUT, "MBTI manquant"))
    if not isinstance(interests, list) or not isinstance(strengths, list):
        raise HTTPException(status_code=400, detail=err(EC.ANALYSIS_BAD_INPUT, "Intérêts/forces mal formés"))

    profiles = load_reference_profiles()
    keywords = {k.strip().lower() for k in (interests + strengths) if isinstance(k, str)}
    if mbti_code:
        keywords.add(mbti_code.split('-')[0].lower())

    scored = [_score_profile(p, keywords) for p in profiles]
    scored.sort(key=lambda x: x["score"], reverse=True)
    top_matches = scored[:3]

    studies: List[str] = []
    companies: List[str] = []
    estimated_cost = 0.0
    for match in top_matches:
        for edu in match["education"]:
            school = edu.get("school") or "Établissement"
            degree = edu.get("degree") or "Formation"
            studies.append(f"{degree} — {school}")
            years = edu.get("duration_years") or 1
            base = 3500 if "Bac+3" in (edu.get("degree_type") or "") else 5500
            estimated_cost += base * years
        for exp in match["experiences"]:
            company = exp.get("company")
            if company and company not in companies:
                companies.append(company)

    estimated_cost = round(estimated_cost or 8000, 2)

    return {
        "matches": top_matches,
        "recommended_studies": studies[:5],
        "recommended_companies": companies[:5],
        "estimated_cost": estimated_cost,
    }


def build_plan_insights(mbti_code: str, interests: List[str], strengths: List[str]) -> Dict:
    try:
        return compare_profiles(mbti_code=mbti_code, interests=interests, strengths=strengths)
    except HTTPException as exc:
        # Propager tel quel
        raise exc
