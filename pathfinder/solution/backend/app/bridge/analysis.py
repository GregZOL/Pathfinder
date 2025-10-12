"""Mount the existing Pathfinder AI Analysis app as a sub-application.

This bridge keeps the codebases separate and integrates by mounting
`Back-end/Solution` FastAPI app under `/ai` if present.
"""
from __future__ import annotations

from pathlib import Path
import sys
from typing import Optional

from fastapi import FastAPI


def _find_back_end_dir(start: Path) -> Optional[Path]:
    """Ascend directories to locate the repository's `Back-end` folder."""
    for ancestor in start.parents:
        candidate = ancestor / "Back-end"
        if candidate.exists() and candidate.is_dir():
            return candidate
    return None


def mount_analysis_subapp(app: FastAPI) -> bool:
    """Attempt to import and mount the existing Analysis app at `/ai`.

    Returns True if successfully mounted, else False (no-op).
    """
    here = Path(__file__).resolve()
    back_end = _find_back_end_dir(here)
    if not back_end:
        return False

    # Ensure `Back-end` is importable as a top-level containing `Solution` package
    sys.path.insert(0, str(back_end))
    try:
        from Solution.app.main import app as analysis_app  # type: ignore
    except Exception:
        return False

    # Mount under `/ai` to avoid route collisions
    app.mount("/ai", analysis_app)
    return True

