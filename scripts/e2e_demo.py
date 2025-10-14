#!/usr/bin/env python3
"""
E2E demo script that runs a full Pathfinder flow against a running API.

Requirements:
- Backend running locally (make dev) on http://127.0.0.1:8000
- Dependencies installed (make setup)

Usage:
  python scripts/e2e_demo.py

Optional env:
  API_BASE_URL  (default: http://127.0.0.1:8000)
  BETA_CODE     (default: PF-BETA-2025)
"""

from __future__ import annotations

import os
import sys
import time
from typing import Any, Dict

import httpx


def log(step: str) -> None:
    print(f"[E2E] {step}")


def main() -> int:
    base_url = os.getenv("API_BASE_URL", "http://127.0.0.1:8000").rstrip("/")
    beta_code = os.getenv("BETA_CODE", "PF-BETA-2025")
    email = f"e2e_demo_{int(time.time()*1000)}@example.com"
    password = "secret123"

    headers: Dict[str, str] = {}

    try:
        with httpx.Client(base_url=base_url, timeout=10.0) as client:
            # Health
            log("Health check …")
            r = client.get("/health")
            r.raise_for_status()
            assert r.json().get("ok") is True

            # Register
            log(f"Register {email} …")
            r = client.post("/auth/register", json={"email": email, "password": password})
            r.raise_for_status()
            token = r.json()["access_token"]
            headers = {"Authorization": f"Bearer {token}"}

            # Me
            log("Fetch /auth/me …")
            r = client.get("/auth/me", headers=headers)
            r.raise_for_status()
            assert r.json()["email"] == email

            # Catalog
            log("List occupations …")
            r = client.get("/catalog/occupations")
            r.raise_for_status()
            occs = r.json()
            assert isinstance(occs, list) and len(occs) >= 1
            occ_id = occs[0]["id"]

            # MBTI questions
            log("Fetch MBTI questions …")
            r = client.get("/assessments/mbti")
            r.raise_for_status()
            items = r.json()["items"]
            answers = {it["id"]: 1 for it in items}

            # Score
            log("Score MBTI …")
            r = client.post("/assessments/mbti/score", json={"answers": answers}, headers=headers)
            r.raise_for_status()
            mbti_code = r.json()["code"]

            # Recommendation
            log("Get recommendations …")
            r = client.post(
                "/recommendation/suggest",
                json={"mbti_code": mbti_code, "interests": ["data", "web"], "strengths": ["python", "sql"]},
                headers=headers,
            )
            r.raise_for_status()
            recs = r.json()
            assert isinstance(recs, list)

            # Plan preview
            log("Preview plan …")
            r = client.post("/plans/preview", json={"occupation_id": occ_id}, headers=headers)
            r.raise_for_status()
            preview_text = r.json().get("preview_text", "")
            assert isinstance(preview_text, str) and preview_text

            # Unlock + fetch plan
            log("Unlock plan …")
            r = client.post(
                "/plans/unlock",
                json={"beta_code": beta_code, "occupation_id": occ_id},
                headers=headers,
            )
            r.raise_for_status()
            plan_id = r.json()["id"]

            log("Fetch plan …")
            r = client.get(f"/plans/{plan_id}", headers=headers)
            r.raise_for_status()
            body: Dict[str, Any] = r.json()
            assert body.get("unlocked") is True

            print("\n=== E2E DEMO SUCCESS ===")
            print(f"User: {email}")
            print(f"Plan ID: {plan_id}")
            return 0

    except (httpx.RequestError, httpx.HTTPStatusError, AssertionError) as exc:
        print("\n[X] E2E DEMO FAILED:", exc)
        print("Hint: Ensure backend is running: make dev")
        return 1


if __name__ == "__main__":
    sys.exit(main())

