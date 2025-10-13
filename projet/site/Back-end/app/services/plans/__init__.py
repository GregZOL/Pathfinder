"""Wrapper vers la couche `projet.solution.App` pour la génération de plan."""

from projet.solution.App.services.plans.generator import generate_plan  # type: ignore

__all__ = ["generate_plan"]
