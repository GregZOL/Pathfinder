from fastapi.testclient import TestClient
from Solution.app.main import app


client = TestClient(app)


def _ingest_fixture():
    items = [
        {
            "profile_id": "p1",
            "headline": "Développeur Python Junior",
            "summary": "Aime l'IA et l'analyse de données",
            "experiences": [{"title": "Stagiaire Data", "description": "Pandas, visualisation"}],
            "skills": ["python", "pandas", "visualisation"],
            "education": ["BUT Info"],
            "industries": ["Tech"],
            "languages": ["fr", "en"],
            "location_region": "IDF",
        },
        {
            "profile_id": "p2",
            "headline": "Assistant Marketing Digital",
            "summary": "Social media, contenu, SEO",
            "experiences": [{"title": "Community Manager", "description": "Instagram, TikTok"}],
            "skills": ["seo", "social media", "contenu"],
            "education": ["Licence Com"],
            "industries": ["Marketing"],
            "languages": ["fr"],
            "location_region": "Lyon",
        },
    ]
    r = client.post("/profiles/ingest", json=items)
    assert r.status_code == 200
    r = client.post("/profiles/reindex")
    assert r.status_code == 200


def test_health():
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json()["status"] == "ok"


def test_analysis_run_and_get():
    _ingest_fixture()
    payload = {
        "mbti_axes": {"EI": 0.2, "SN": -0.1, "TF": 0.3, "JP": -0.2},
        "interests": ["Tech", "Data"],
        "skills_self": {"python": 4, "seo": 2},
        "constraints": {"max_study_years": 3},
        "free_text": "Je veux travailler en data et IA",
    }
    r = client.post("/analysis/run", json=payload)
    assert r.status_code == 200
    data = r.json()
    assert data["analysis_id"]
    assert len(data["matches"]) >= 1
    assert len(data["recommended_careers"]) >= 1
    assert data["pathway"]["steps"]

    # GET by id
    rid = data["analysis_id"]
    r2 = client.get(f"/analysis/{rid}")
    assert r2.status_code == 200
    assert r2.json()["analysis_id"] == rid

