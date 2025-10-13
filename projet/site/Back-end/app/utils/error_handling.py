from __future__ import annotations

"""Helpers pour formater des réponses d'erreur lisibles.

A quoi ça sert:
- Donner des messages d'erreur cohérents (code court + message + hint)
  pour faciliter le debug côté front et en local.

Comment ça marche:
- `err(code, message, hint=None, **extra)` construit un dict JSON prêt
  à être renvoyé en `detail` d'une HTTPException.

Résultat attendu:
- Des erreurs JSON homogènes, faciles à journaliser et afficher.
"""

from typing import Any, Dict, Optional, Union
from app.utils.error_codes import ErrorCode


def err(code: Union[str, ErrorCode], message: str, hint: Optional[str] = None, **extra: Any) -> Dict[str, Any]:
    code_str = code.value if isinstance(code, ErrorCode) else str(code)
    payload: Dict[str, Any] = {"code": code_str, "message": message}
    if hint:
        payload["hint"] = hint
    if extra:
        payload["context"] = extra
    return payload
