import time
from fastapi.testclient import TestClient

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

