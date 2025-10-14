#!/usr/bin/env bash
set -euo pipefail

# Wrapper to run all tests (backend + solution/App)

PYTHONPATH=projet/site/Back-end python3 -m pytest -q projet/site/Back-end/tests
PYTHONPATH=.:projet/site/Back-end python3 -m pytest -q projet/solution/App/tests

