"""Schemas pour les paiements (simulation)."""

from __future__ import annotations

from pydantic import BaseModel, Field


class CheckoutIn(BaseModel):
    """Payload pour initier un paiement."""

    amount: float = Field(..., gt=0, description="Montant en euros")


class CheckoutOut(BaseModel):
    """Réponse après paiement."""

    status: str
    transaction_id: str

