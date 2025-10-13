"""Services métiers partagés entre backend et solution."""

from .analysis import compare_profiles, build_plan_insights  # noqa: F401
from .recommendation import suggest_with_catalog  # noqa: F401
from .payments import process_checkout  # noqa: F401
from .plans.generator import generate_plan  # noqa: F401
from .assessments import score_mbti  # noqa: F401

__all__ = [
    "compare_profiles",
    "build_plan_insights",
    "suggest_with_catalog",
    "process_checkout",
    "generate_plan",
    "score_mbti",
]
