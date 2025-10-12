"""Minimal scoring for MBTI-like test.

Computes four dimensions (EI, SN, TF, JP) from Likert responses.
Each question id is expected to start with the dimension prefix, e.g.,
`EI_1`, `SN_2`, etc. Values are in the range [-2, +2].
"""
from __future__ import annotations

from typing import Dict, Tuple


def score_mbti(answers: Dict[str, float]) -> Tuple[str, dict]:
    """Compute MBTI-like code and raw scores from answers.

    Args:
        answers: Mapping question_id -> numeric value in [-2..+2].

    Returns:
        A tuple of (code, dims) where code is a string like "INTJ-A"
        and dims is a dict with raw totals for EI, SN, TF, JP.
    """
    dims = {"EI": 0.0, "SN": 0.0, "TF": 0.0, "JP": 0.0}
    for qid, val in answers.items():
        trait = qid.split("_")[0]
        if trait in dims:
            try:
                dims[trait] += float(val)
            except Exception:
                continue
    code = "".join(
        [
            "E" if dims["EI"] > 0 else "I",
            "S" if dims["SN"] > 0 else "N",
            "T" if dims["TF"] > 0 else "F",
            "J" if dims["JP"] > 0 else "P",
        ]
    ) + "-A"
    return code, dims

