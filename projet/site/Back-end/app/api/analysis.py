"""Analyse API.

Routes:
- POST /analysis/compare : compare les résultats utilisateur aux profils référence.
"""

from __future__ import annotations

from fastapi import APIRouter, Depends

from app.core.security import get_current_user
from app.services.analysis import compare_profiles
from app.schemas.analysis import CompareIn, CompareOut


router = APIRouter()


@router.post("/compare", response_model=CompareOut)
def compare(payload: CompareIn, user=Depends(get_current_user)) -> CompareOut:
    """Compare le profil utilisateur avec une base de référence.

    - Paramètres : MBTI, intérêts, forces (listes).
    - Dépendance : utilisateur connecté (JWT).
    - Résultat : correspondances + suggestions d'études/entreprises + coût estimé.
    """
    result = compare_profiles(
        mbti_code=payload.mbti_code,
        interests=payload.interests,
        strengths=payload.strengths,
    )
    return CompareOut(**result)
