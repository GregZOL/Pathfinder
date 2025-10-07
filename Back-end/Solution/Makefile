PY=python
UVICORN=uvicorn

.PHONY: dev test reindex

dev:
	$(UVICORN) Solution.app.main:app --reload

test:
	$(PY) -m pytest -q Solution/tests

reindex:
	$(PY) -c "from Solution.app.dependencies import get_indexing_service, get_profiles_repo; svc=get_indexing_service(); repo=get_profiles_repo(); svc.rebuild_all(repo.load_all()) or print('OK')"
