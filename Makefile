## Makefile (simple) pour dev/test local du backend Pathfinder.

.PHONY: help setup dev test fe clean

PY ?= python
UVICORN ?= uvicorn

help:
	@echo "Targets:"
	@echo "  setup  - pip install backend deps"
	@echo "  dev    - run API (http://127.0.0.1:8000)"
	@echo "  test   - pytest backend tests"
	@echo "  fe     - serve Front-end static files on :8080"
	@echo "  clean  - remove SQLite DB and caches"

setup:
	$(PY) -m pip install -r solution/backend/requirements.txt

dev:
	cd solution/backend && \
	  BETA_CODE=$${BETA_CODE:-PF-BETA-2025} $(UVICORN) app.main:app --reload

test:
	PYTHONPATH=solution/backend $(PY) -m pytest -q solution/backend/tests

fe:
	cd Front-end && $(PY) -m http.server 8080

clean:
	rm -f solution/backend/pathfinder.db
	rm -rf solution/backend/.pytest_cache solution/backend/__pycache__
	rm -rf .pytest_cache __pycache__
