"""Routes de paiement simulées (démo)."""

from __future__ import annotations

from fastapi import APIRouter, HTTPException

from app.utils.error_handling import err
from app.utils.error_codes import ErrorCode as EC
from app.schemas.payments import CheckoutIn, CheckoutOut
from app.services.payments import process_checkout

router = APIRouter()


@router.post("/checkout", response_model=CheckoutOut)
def checkout(payload: CheckoutIn) -> CheckoutOut:
    try:
        result = process_checkout(payload.amount)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=err(EC.PAY_INVALID, str(exc), hint="Doit être > 0")) from exc
    return CheckoutOut(**result)
