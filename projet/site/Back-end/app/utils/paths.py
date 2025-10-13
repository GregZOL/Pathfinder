"""Utilities to access project paths (project root, data directories).

This module centralises path calculations so other modules can locate
shared data files (catalogue JSON, MBTI questions, profiles, etc.)
without hard-coding relative paths that will change during the refonte.
"""

from __future__ import annotations

from pathlib import Path


def project_root() -> Path:
    """Return the root directory of the repository."""
    return Path(__file__).resolve().parents[4]


def data_root() -> Path:
    """Return the root directory containing shared data outputs."""
    return project_root() / "base-de-donnee" / "output"


def catalog_data_dir() -> Path:
    """Path to catalogue JSON files (occupations, pathways, resources)."""
    return data_root() / "catalog"


def assessments_data_dir() -> Path:
    """Path to assessment data (MBTI questions, etc.)."""
    return data_root() / "assessments"


def profiles_data_dir() -> Path:
    """Path to reference profile datasets (JSONL/JSON)."""
    return data_root() / "profiles"

