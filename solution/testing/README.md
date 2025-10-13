Pathfinder — Local Test Environment

Overview
- This document describes how to test the backend locally.

Prerequisites
- Python 3.10+
- Optional: Docker (if you prefer containers)

Setup
- Create and activate a virtualenv:
  - `python -m venv .venv && source .venv/bin/activate`
- Install backend deps:
  - `make setup`

Run
- `make dev`
- API: http://127.0.0.1:8000 (docs at /docs)

Tests
- `make test`

Integration samples
- Sample profiles are located under `projet/base-de-donnee/output/profiles/` (e.g. `profiles_sample.json`).

Notes
- The backend uses SQLite by default (`projet/site/Back-end/pathfinder.db`, créé automatiquement). `make clean` supprime également `./pathfinder.db` généré lors des tests.
