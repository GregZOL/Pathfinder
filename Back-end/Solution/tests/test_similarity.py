from Solution.app.services.similarity_service import SimilarityService


def test_weights_normalization():
    svc = SimilarityService()
    w = svc.normalize_weights({"a": 2, "b": 2, "c": 1})
    assert round(sum(w.values()), 5) == 1.0


def test_combine_scores():
    svc = SimilarityService()
    per_view = {"profile_text": 0.8, "skills": 0.6, "industries": 0.4}
    weights = {"profile_text": 0.5, "skills": 0.3, "industries": 0.2}
    s = svc.combine(per_view, weights)
    assert 0.0 <= s <= 1.0
    assert s > 0.5

