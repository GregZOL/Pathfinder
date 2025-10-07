from Solution.app.services.explanation_service import ExplanationService
from Solution.app.schemas.analysis_outputs import Match, FeatureContribution, RecommendedCareer


def test_explanations_basic():
    svc = ExplanationService()
    matches = [
        Match(
            profile_id="p1",
            score=0.8,
            per_view={"profile_text": 0.9, "skills": 0.7},
            features_contributives=[FeatureContribution(kind="common_skill", value="python", weight=0.6)],
        )
    ]
    recos = [RecommendedCareer(title="Data Analyst", industry="Tech", score=0.7, reasons=["Compétences alignées"])]
    out = svc.build_from_matches(matches, recos)
    assert out["similarities"]
    assert out["recommendations"]

