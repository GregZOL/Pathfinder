"""Proxy vers `projet.solution.App.services.analysis`.

Cette étape prépare la séparation des responsabilités : la logique reste
accessible depuis le backend tout en vivant dans `solution/App`.
"""

from __future__ import annotations

from projet.solution.App.services.analysis import compare_profiles, build_plan_insights  # type: ignore

__all__ = ["compare_profiles", "build_plan_insights"]
