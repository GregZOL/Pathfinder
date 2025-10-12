Pathfinder MVP — Solution

Overview
- This is a standalone, minimal FastAPI backend implementing the requested MVP under `pathfinder/solution`.
- It does not modify any existing code; everything is self-contained here.
- A bridge mounts the existing Pathfinder AI Analysis app (`Back-end/Solution`) under `/ai` if present, keeping codebases separate.

Quickstart
- Create a virtualenv and install deps:
  - `python -m venv .venv && source .venv/bin/activate`
  - `pip install -r pathfinder/solution/backend/requirements.txt`
  - (Optional for bridge) `pip install -r Back-end/Solution/requirements.txt`
- Run the server:
  - `export BETA_CODE=PF-BETA-2025`
  - `cd pathfinder/solution/backend && uvicorn app.main:app --reload`
- Open docs: http://127.0.0.1:8000/docs
  - If `Back-end/Solution` exists, its API is mounted at `/ai` (e.g., `/ai/analysis/run`).

Environment
- `SECRET_KEY` (default: `DEV_ONLY_CHANGE_ME`)
- `BETA_CODE` (default: `PF-BETA-2025`)
- `MYSQL_DSN` (optional; if set, app uses MySQL via SQLAlchemy)
- `JWT_EXP_HOURS` (default: `12`)

Database
- Defaults to SQLite at `pathfinder/solution/backend/pathfinder.db`.
- Tables are created automatically at startup.
- If the catalog tables are empty, seed data is imported automatically from bundled JSON files.

Endpoints (MVP)
- Auth: `POST /auth/register`, `POST /auth/login`, `GET /auth/me`
- Assessments: `GET /assessments/mbti`, `POST /assessments/mbti/score`
- Catalog: `GET /catalog/occupations`, `GET /catalog/occupations/{id}`
- Recommendation: `POST /recommendation/suggest`
- Plans (paywall fake): `POST /plans/preview`, `POST /plans/unlock`, `GET /plans/{id}`
- Admin: `POST /admin/seed/catalog` (role ADMIN or if no admin exists)
- Bridge (mounted if present):
  - AI Analysis: `/ai/analysis/*`, `/ai/profiles/*`, `/ai/health`

Notes
- JSON fields are stored as TEXT in SQLite and serialized/deserialized in code.
- The paywall is simulated with a `beta_code` checked against `BETA_CODE` env var.
- Minimal smoke tests are provided under `backend/tests`.
 - No code is moved or modified in `Back-end/Solution`; integration is via FastAPI sub-app mounting.
