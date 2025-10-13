"""Scoring et outils liés aux évaluations MBTI."""

from __future__ import annotations

from typing import Dict, Tuple


def score_mbti(answers: Dict[str, float]) -> Tuple[str, Dict[str, float]]:
    """Calcule un code MBTI simplifié et les totaux par axe.

    Args:
        answers: dictionnaire question_id -> score dans [-2..+2].

    Returns:
        (code MBTI, totaux par axe).
    """
    totals = {"EI": 0.0, "SN": 0.0, "TF": 0.0, "JP": 0.0}
    for qid, value in answers.items():
        axis = qid.split("_")[0]
        if axis in totals:
            try:
                totals[axis] += float(value)
            except (TypeError, ValueError):
                continue
    code = "".join([
        "E" if totals["EI"] >= 0 else "I",
        "S" if totals["SN"] >= 0 else "N",
        "T" if totals["TF"] >= 0 else "F",
        "J" if totals["JP"] >= 0 else "P",
    ]) + "-A"
    return code, totals


__all__ = ["score_mbti"]
