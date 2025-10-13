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
- A small sample of profiles is provided at `solution/testing/data/profiles_sample.json` (for custom tooling or demos).

Notes
- The backend uses SQLite by default (`solution/backend/pathfinder.db`). Delete it with `make clean` to reset.
