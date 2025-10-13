#!/usr/bin/env bash
set -e
PYTHONPATH=projet/site/Back-end python3 -m pytest -q projet/site/Back-end/tests
PYTHONPATH=.:projet/site/Back-end python3 -m pytest -q projet/solution/App/tests
