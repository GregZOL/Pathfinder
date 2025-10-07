from fastapi.testclient import TestClient
from app.main import app


client = TestClient(app)


def _ingest_fixture():
    items = [
        {
            "profile_id": "p1",
            "headline": "Développeur Python Junior",
            "summary": "Aime l'IA et l'analyse de données",
            "experiences": [
                {
                    "company": "StartupX",
                    "title": "Stagiaire Data",
                    "industry": "Tech",
                    "start_date": "2023-06-01",
                    "end_date": "2023-12-01",
                    "role_type": "Internship",
                    "city": "Paris",
                    "country": "France",
                    "duration_months": 6,
                    "description": "Pandas, visualisation"
                }
            ],
            "skills": ["python", "pandas", "visualisation"],
            "education": [
                {
                    "school": "IUT Info",
                    "degree": "BUT Informatique",
                    "degree_type": "BUT",
                    "start_date": "2021-09-01",
                    "end_date": "2024-06-01",
                    "city": "Paris",
                    "country": "France"
                }
            ],
            "industries": ["Tech"],
            "languages": [{"language": "fr", "level": "Native"}, {"language": "en", "level": "B2"}],
            "location_region": "IDF",
        },
        {
            "profile_id": "p2",
            "headline": "Assistant Marketing Digital",
            "summary": "Social media, contenu, SEO",
            "experiences": [
                {
                    "company": "BrandCo",
                    "title": "Community Manager",
                    "industry": "Marketing",
                    "start_date": "2022-01-01",
                    "end_date": "2023-01-01",
                    "role_type": "Full-time",
                    "city": "Lyon",
                    "country": "France",
                    "duration_months": 12,
                    "description": "Instagram, TikTok"
                }
            ],
            "skills": ["seo", "social media", "contenu"],
            "education": [
                {
                    "school": "Univ Com",
                    "degree": "Licence Communication",
                    "start_date": "2019-09-01",
                    "end_date": "2022-06-01",
                    "city": "Lyon",
                    "country": "France"
                }
            ],
            "industries": ["Marketing"],
            "languages": [{"language": "fr", "level": "Native"}],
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
