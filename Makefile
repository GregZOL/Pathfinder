## Makefile (simple) pour dev/test local du backend Pathfinder.

.PHONY: help setup dev test e2e demo-e2e fe clean doctor doctor-py

# Use python3 by default (macOS/Linux often expose only `python3`)
PY ?= python3
UVICORN ?= uvicorn

help:
	@echo "Targets:"
	@echo "  setup  - pip install backend deps"
	@echo "  dev    - run API (http://127.0.0.1:8000)"
	@echo "  test   - pytest backend tests"
	@echo "  e2e    - run end-to-end tests only"
	@echo "  demo-e2e - run live demo flow against running API"
	@echo "  fe     - serve Front-end static files on :8080"
	@echo "  clean  - remove SQLite DB and caches"
	@echo "  doctor - quick checks and helpful hints"

setup:
	$(PY) -m pip install -r projet/site/Back-end/requirements.txt

dev:
	cd projet/site/Back-end && \
	  BETA_CODE=$${BETA_CODE:-PF-BETA-2025} $(UVICORN) app.main:app --reload

test:
	PYTHONPATH=projet/site/Back-end $(PY) -m pytest -q projet/site/Back-end/tests
	PYTHONPATH=.:projet/site/Back-end $(PY) -m pytest -q projet/solution/App/tests

e2e:
	PYTHONPATH=projet/site/Back-end $(PY) -m pytest -q projet/site/Back-end/tests/e2e

demo-e2e:
	PYTHONPATH=.:projet/site/Back-end $(PY) scripts/e2e_demo.py

fe:
	cd projet/site/Front-end && $(PY) -m http.server 8080

clean:
	rm -f pathfinder.db projet/site/Back-end/pathfinder.db
	rm -rf projet/site/Back-end/.pytest_cache projet/site/Back-end/__pycache__
	rm -rf .pytest_cache __pycache__

doctor:
	@echo "== Pathfinder Doctor =="; \
	which python3 >/dev/null 2>&1 || { echo "[X] python3 not found"; exit 1; }; \
	python3 -c 'import sys; print("[✓] Python", sys.version)' || true; \
	python3 -c 'import fastapi,sqlalchemy; print("[✓] FastAPI/SQLAlchemy OK")' || echo "[X] Missing deps. Run: make setup"; \
	python3 -c 'import uvicorn; print("[✓] Uvicorn OK")' || echo "[X] Uvicorn missing: pip install uvicorn"; \
	( command -v node >/dev/null 2>&1 && node --version && command -v npm >/dev/null 2>&1 && npm --version && echo "[✓] Node/npm present (Front-end bundling)" ) || echo "[!] Node/npm not found (optional, for Front-end bundling)"; \
	( curl -s http://127.0.0.1:8000/health | grep '"ok": true' >/dev/null 2>&1 && echo "[✓] Backend up at :8000" ) || echo "[!] Backend not responding. Start it with: make dev"; \
	( curl -s http://127.0.0.1:8080/public/index.html >/dev/null 2>&1 && echo "[✓] Frontend up at :8080" ) || echo "[!] Frontend not responding. Start it with: make fe"; \
	echo "Frontend: open http://127.0.0.1:8080/public/index.html (make fe)"; \
	echo "If CORS issues: backend allows http://127.0.0.1:8080 et http://localhost:8080";

generate-data:
	cd projet/base-de-donnee/generateur-de-donnees && \
	  $(PY) generator.py -n $${NUM:-200} --seed $${SEED:-42} --out ../output/profiles

doctor-py:
	PYTHONPATH=.:projet/site/Back-end $(PY) scripts/doctor.py
