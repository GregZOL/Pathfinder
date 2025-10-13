from fastapi.testclient import TestClient
import time

from app.main import app


client = TestClient(app)


def auth_headers(token: str) -> dict[str, str]:
    return {"Authorization": f"Bearer {token}"}


def test_full_mvp_flow():
    # Register unique user
    email = f"mvp{int(time.time()*1000)}@example.com"
    r = client.post("/auth/register", json={"email": email, "password": "secret123"})
    assert r.status_code == 200
    token = r.json()["access_token"]

    # Me
    r = client.get("/auth/me", headers=auth_headers(token))
    assert r.status_code == 200
    assert r.json()["email"] == email

    # Catalog list and pick an occupation
    r = client.get("/catalog/occupations")
    assert r.status_code == 200
    occs = r.json()
    assert isinstance(occs, list) and len(occs) >= 1
    occ_id = occs[0]["id"]

    # MBTI questions and scoring
    r = client.get("/assessments/mbti")
    assert r.status_code == 200
    items = r.json()["items"]
    answers = {q["id"]: 1 for q in items}
    r = client.post("/assessments/mbti/score", json={"answers": answers}, headers=auth_headers(token))
    assert r.status_code == 200
    code = r.json()["code"]

    # Recommendation
    r = client.post(
        "/recommendation/suggest",
        json={"mbti_code": code, "interests": ["data", "web"], "strengths": ["python", "sql"]},
        headers=auth_headers(token),
    )
    assert r.status_code == 200
    assert isinstance(r.json(), list)

    # Plan preview
    r = client.post("/plans/preview", json={"occupation_id": occ_id}, headers=auth_headers(token))
    assert r.status_code == 200
    assert "preview_text" in r.json()

    # Unlock and get plan
    r = client.post(
        "/plans/unlock",
        json={"beta_code": "PF-BETA-2025", "occupation_id": occ_id},
        headers=auth_headers(token),
    )
    assert r.status_code == 200
    plan_id = r.json()["id"]

    r = client.get(f"/plans/{plan_id}", headers=auth_headers(token))
    assert r.status_code == 200
    assert r.json()["unlocked"] is True

