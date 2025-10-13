"""Télémétrie minimale (journal d'événements).

A quoi ça sert:
- Noter quelques événements produits (vue reco, preview plan, etc.).

Comment ça marche:
- On écrit dans la table `events_audit` un type + payload JSON
  optionnel + (éventuellement) un user_id.

Résultat attendu:
- Une trace simple exploitable plus tard.
"""
from __future__ import annotations

import json
from typing import Any, Optional
from sqlalchemy.orm import Session

from app.db.models import EventAudit


def log_event(db: Session, event_type: str, payload: Optional[dict[str, Any]] = None, user_id: int | None = None) -> None:
    """Enregistre un petit événement d'audit.

    A quoi ça sert: garder une trace.
    Comment ça marche: insertion 1 ligne dans la table `events_audit`.
    Résultat attendu: commit en base (pas d'exception).
    """
    ev = EventAudit(user_id=user_id, event_type=event_type, payload_json=json.dumps(payload or {}))
    db.add(ev)
    db.commit()
