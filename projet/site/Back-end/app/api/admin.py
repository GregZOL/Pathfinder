"""Admin endpoints for seeding catalog and bootstrap minimal admin.

The seed endpoint accepts an optional JSON payload or uses bundled data.
Access is restricted to ADMIN unless no admin exists yet.
"""
from __future__ import annotations

import json
from typing import Any
from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session

from app.core.security import get_current_user
from app.db.session import get_db
from app.db.models import User, Occupation, PathwayTemplate
from app.services.catalog import ensure_seed_data
from app.services.telemetry import log_event
from app.utils.error_handling import err
from app.utils.error_codes import ErrorCode as EC


router = APIRouter()


class CatalogSeedIn(BaseModel):
    occupations: list[dict] | None = None
    pathways: list[dict] | None = None


def has_admin(db: Session) -> bool:
    return db.query(User).filter(User.role == "ADMIN").count() > 0


@router.post("/seed/catalog")
def seed_catalog(payload: CatalogSeedIn | None = None, db: Session = Depends(get_db), user=Depends(get_current_user)):
    """Seed catalog from provided JSON lists or from bundled data.

    Access control:
    - If an ADMIN user exists: only ADMIN may call this endpoint.
    - If no ADMIN yet: any authenticated user may initialize data once.
    """
    if has_admin(db) and user.role != "ADMIN":
        raise HTTPException(status_code=403, detail=err(EC.ADMIN_ONLY, "Réservé aux administrateurs", hint="Connectez-vous avec un compte ADMIN"))

    if payload and payload.occupations:
        # Clear and insert provided occupations
        db.query(Occupation).delete()
        for item in payload.occupations:
            db.add(
                Occupation(
                    title=item.get("title"),
                    industry=item.get("industry"),
                    skills_json=json.dumps(item.get("skills", [])),
                    softskills_json=json.dumps(item.get("softskills", [])),
                    tags_json=json.dumps(item.get("tags", [])),
                )
            )
        db.commit()
    else:
        ensure_seed_data(db)

    if payload and payload.pathways:
        db.query(PathwayTemplate).delete()
        for p in payload.pathways:
            db.add(
                PathwayTemplate(
                    occupation_id=int(p.get("occupation_id")),
                    steps_json=json.dumps(p.get("steps", [])),
                    resources_json=json.dumps(p.get("resources", [])),
                )
            )
        db.commit()

    log_event(db, event_type="catalog_seeded", payload={"by": user.email}, user_id=user.id)
    return {"ok": True}


@router.post("/bootstrap-admin")
def bootstrap_admin(db: Session = Depends(get_db), user=Depends(get_current_user)):
    """Promote the first caller to ADMIN if no admin exists yet (dev helper)."""
    if has_admin(db):
        raise HTTPException(status_code=400, detail=err(EC.ADMIN_EXISTS, "Un admin existe déjà", hint="Utilisez un compte admin ou videz la DB"))
    u = db.get(User, user.id)
    u.role = "ADMIN"
    db.commit()
    return {"ok": True, "role": u.role}
