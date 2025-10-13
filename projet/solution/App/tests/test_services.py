import sys
from pathlib import Path

import pytest

# Ensure backend utils are importable (paths, error handling)
BACKEND_APP = Path(__file__).resolve().parents[3] / "site" / "Back-end"
if str(BACKEND_APP) not in sys.path:
    sys.path.insert(0, str(BACKEND_APP))

from projet.solution.App.services.analysis import compare_profiles  # type: ignore
from projet.solution.App.services.recommendation import suggest_with_catalog  # type: ignore
from projet.solution.App.services.payments import process_checkout  # type: ignore
from projet.solution.App.services.plans.generator import generate_plan  # type: ignore
from projet.solution.App.services.assessments import score_mbti  # type: ignore
from app.utils.paths import catalog_data_dir, profiles_data_dir  # type: ignore


def test_score_mbti_simple():
    answers = {
        "EI_1": 2,
        "SN_1": -1,
        "TF_1": 2,
        "JP_1": -2,
    }
    code, dims = score_mbti(answers)
    assert code.endswith("-A")
    assert set(dims.keys()) == {"EI", "SN", "TF", "JP"}


def test_recommendation_suggest_with_catalog():
    # load small catalog sample
    import json

    catalog_file = catalog_data_dir() / "occupations.json"
    occupations = json.loads(catalog_file.read_text(encoding="utf-8"))
    results = suggest_with_catalog(
        mbti_code="INTJ-A",
        interests=["data"],
        strengths=["python"],
        occupations=occupations,
        top=3,
    )
    assert results, "should return suggestions"
    assert isinstance(results[0]["score"], int)


def test_payment_process_checkout():
    out = process_checkout(49.0)
    assert out["status"] == "paid"
    assert out["transaction_id"]
    with pytest.raises(ValueError):
        process_checkout(0)


def test_analysis_compare_profiles():
    # load sample profiles
    result = compare_profiles(
        mbti_code="INTJ-A",
        interests=["data"],
        strengths=["python"],
    )
    assert result["matches"], "should have matches"
    assert "estimated_cost" in result


def test_plan_generator_integration():
    user = {"id": 1, "email": "demo@example.com"}
    occupation = {"title": "Développeur Web", "steps": ["Étudier HTML", "Publier un portfolio"], "skills": ["python"]}
    plan_text = generate_plan(
        user=user,
        occupation=occupation,
        mbti_code="INTJ-A",
        resources=[{"title": "OpenClassrooms", "url": "https://openclassrooms.com"}],
        profile={"education_level": "Licence"},
        insights={
            "matches": [
                {"headline": "Profil A", "score": 0.8, "matching_keywords": ["python"], "education": [], "experiences": []}
            ],
            "recommended_studies": ["Master Data"],
            "recommended_companies": ["Entreprise X"],
            "estimated_cost": 12000,
        },
    )
    assert "Parcours individualisé" in plan_text
    assert "Développeur Web" in plan_text
