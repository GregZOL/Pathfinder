"""Smoke tests for the MVP API.

Includes a sys.path shim so the test can run directly via `python test_smoke.py`
without needing PYTHONPATH to be set. Pytest users can ignore this.
"""
import time
import sys
from pathlib import Path
from fastapi.testclient import TestClient

# Ensure `app` package is importable when running this file directly
BACKEND_DIR = Path(__file__).resolve().parents[2]
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

from app.main import app


client = TestClient(app)


def auth_headers(token: str) -> dict[str, str]:
    return {"Authorization": f"Bearer {token}"}


def test_health():
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json().get("ok") is True


def test_register_login_me_and_mbti():
    email = f"user{int(time.time()*1000)}@example.com"
    # Register
    r = client.post("/auth/register", json={"email": email, "password": "secret123"})
    assert r.status_code == 200
    token = r.json()["access_token"]

    # Me
    r = client.get("/auth/me", headers=auth_headers(token))
    assert r.status_code == 200
    assert r.json()["email"] == email

    # Questions
    r = client.get("/assessments/mbti")
    assert r.status_code == 200
    items = r.json()["items"]
    assert isinstance(items, list) and len(items) > 0

    # Score with neutral answers (1)
    answers = {q["id"]: 1 for q in items}
    r = client.post("/assessments/mbti/score", json={"answers": answers}, headers=auth_headers(token))
    assert r.status_code == 200
    body = r.json()
    assert "code" in body and "dims" in body
