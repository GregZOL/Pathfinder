from fastapi.testclient import TestClient
from app.main import app


client = TestClient(app)


def test_reindex_idempotent():
    items = [
        {"profile_id": "x1", "skills": ["python"], "industries": ["Tech"], "experiences": [{"title": "Dev", "company": "A", "start_date": "2020-01-01"}]},
        {"profile_id": "x2", "skills": ["seo"], "industries": ["Marketing"], "experiences": [{"title": "CM", "company": "B", "start_date": "2019-01-01"}]},
    ]
    client.post("/profiles/ingest", json=items)
    r1 = client.post("/profiles/reindex").json()
    r2 = client.post("/profiles/reindex").json()
    assert r1["profile_text"] == r2["profile_text"]
    assert r1["skills"] == r2["skills"]
    assert r1["industries"] == r2["industries"]
