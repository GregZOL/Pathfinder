"""Heuristique de recommandation métiers.

Cette version fonctionne côté solution/App afin que le backend ne contienne
que la logique d'orchestration (fetch des occupations, appel de cette fonction).
"""

from __future__ import annotations

from typing import List, Dict

# mapping MBTI -> traits (reprise de l'API initiale)
MBTI_TRAITS_MAP: dict[str, list[str]] = {
    "INTJ": ["logique", "autonomie", "abstraction"],
    "INTP": ["analyse", "abstraction", "curiosité"],
    "ENTJ": ["leadership", "organisation", "logique"],
    "ENTP": ["créativité", "débat", "curiosité"],
    "INFJ": ["empathie", "vision", "conseil"],
    "INFP": ["valeurs", "créativité", "empathie"],
    "ENFJ": ["communication", "leadership", "empathie"],
    "ENFP": ["créativité", "énergie", "communication"],
    "ISTJ": ["rigueur", "fiabilité", "organisation"],
    "ISFJ": ["soin", "fiabilité", "empathie"],
    "ESTJ": ["organisation", "pragmatisme", "leadership"],
    "ESFJ": ["soutien", "relationnel", "organisation"],
    "ISTP": ["pratique", "logique", "dépannage"],
    "ISFP": ["pratique", "créativité", "calme"],
    "ESTP": ["action", "réactivité", "pratique"],
    "ESFP": ["énergie", "sociabilité", "créativité"],
}


def suggest_with_catalog(
    mbti_code: str,
    interests: List[str],
    strengths: List[str],
    occupations: List[Dict],
    top: int = 5,
) -> List[Dict]:
    """Retourne une liste de suggestions métiers.

    Args:
        mbti_code: code MBTI utilisateur (ex: INTJ-A).
        interests: centres d'intérêt (liste).
        strengths: compétences fortes (liste).
        occupations: liste de métiers (dict) issus du catalogue.
        top: nombre max de réponses (5 par défaut).

    Returns:
        Liste triée de dict (id, title, score, justification).
    """
    base_code = mbti_code.split("-")[0].upper() if mbti_code else ""
    traits = MBTI_TRAITS_MAP.get(base_code, [])

    def overlap(a: List[str], b: List[str]) -> set[str]:
        return {x.strip().lower() for x in a} & {x.strip().lower() for x in b}

    results: List[Dict] = []
    for occ in occupations:
        skills = occ.get("skills", []) or []
        softskills = occ.get("softskills", []) or []
        tags = occ.get("tags", []) or []
        m1 = len(overlap(skills, strengths))
        m2 = len(overlap(softskills, traits))
        m3 = len(overlap(tags, interests))
        raw = 3 * m1 + 2 * m2 + 2 * m3
        denom = max(1, 3 * len(strengths) + 2 * len(traits) + 2 * len(interests))
        score = int(round(100 * raw / denom))
        reasons = []
        if m1:
            reasons.append("compétences alignées")
        if m2:
            reasons.append("softskills proches du profil")
        if m3:
            reasons.append("intérêts correspondants")
        justification = ", ".join(reasons) if reasons else "affinité générale"
        results.append(
            {
                "id": occ.get("id"),
                "title": occ.get("title", "Profil"),
                "score": score,
                "justification": justification,
            }
        )

    results.sort(key=lambda x: x["score"], reverse=True)
    return results[:top]


__all__ = ["suggest_with_catalog"]
