"""Service de paiement simulé utilisé par l'API."""

from __future__ import annotations

from uuid import uuid4


def process_checkout(amount: float) -> dict:
    """Simule un paiement et renvoie un identifiant de transaction.

    Args:
        amount: Montant en euros (doit être > 0).

    Returns:
        dict avec `status` et `transaction_id`.
    """
    if amount <= 0:
        raise ValueError("Montant invalide")
    return {"status": "paid", "transaction_id": str(uuid4())}


__all__ = ["process_checkout"]
