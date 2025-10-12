"""Minimal telemetry utilities to log product events.

Stores audit events into the `events_audit` table for basic analytics.
"""
from __future__ import annotations

import json
from typing import Any, Optional
from sqlalchemy.orm import Session

from app.db.models import EventAudit


def log_event(db: Session, event_type: str, payload: Optional[dict[str, Any]] = None, user_id: int | None = None) -> None:
    """Insert a simple audit event with optional user context and payload."""
    ev = EventAudit(user_id=user_id, event_type=event_type, payload_json=json.dumps(payload or {}))
    db.add(ev)
    db.commit()

