from Solution.app.services.pathway_service import PathwayService
from Solution.app.schemas.analysis_inputs import UserProfileIn
from Solution.app.schemas.analysis_outputs import Match, FeatureContribution, RecommendedCareer


def test_pathway_contains_steps():
    svc = PathwayService()
    user = UserProfileIn()
    matches = [
        Match(
            profile_id="p1",
            score=0.8,
            per_view={},
            features_contributives=[FeatureContribution(kind="missing_skill", value="python", weight=0.4)],
        )
    ]
    recos = [RecommendedCareer(title="Dev", industry="Tech", score=0.8, reasons=["bonne affinité"])]
    p = svc.build(user, matches, recos)
    assert len(p.steps) >= 2

