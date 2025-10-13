"""Sécurité minimaliste: mots de passe hashés + JWT.

A quoi ça sert:
- Permettre une petite authentification (register/login) sans s'encombrer.

Comment ça marche:
- On hache le mot de passe à l'inscription, on vérifie au login.
- On génère un token JWT signé qui identifie l'utilisateur.
- Une dépendance FastAPI lit le token et renvoie l'utilisateur courant.

Résultat attendu:
- Des endpoints `/auth/*` fonctionnels pour tester l'appli sans friction.
"""
from datetime import datetime, timedelta, timezone
from typing import Optional

from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from jose import jwt, JWTError
from passlib.context import CryptContext
from sqlalchemy.orm import Session

from app.core.config import settings
from app.db.session import get_db
from app.db.models import User


# Contexte de hashage (on évite les soucis de compat avec bcrypt sur certaines plateformes)
# pbkdf2_sha256 est robuste et 100% python — parfait pour des tests/MVP.
pwd_context = CryptContext(schemes=["pbkdf2_sha256"], deprecated="auto")


def get_password_hash(mot_de_passe: str) -> str:
    """Hache un mot de passe en clair.

    A quoi ça sert: ne jamais stocker un mot de passe lisible.
    Comment ça marche: on passe par `passlib` et son contexte.
    Résultat attendu: une chaîne hashée sûre pour stockage.
    """
    return pwd_context.hash(mot_de_passe)


def verify_password(mot_de_passe: str, hash_stocke: str) -> bool:
    """Vérifie un mot de passe en clair contre son hash.

    A quoi ça sert: valider un login.
    Comment ça marche: on laisse `passlib` faire la comparaison.
    Résultat attendu: True/False.
    """
    return pwd_context.verify(mot_de_passe, hash_stocke)


def create_access_token(subject: str, expires_delta: Optional[timedelta] = None) -> str:
    """Crée un petit token JWT signé.

    A quoi ça sert: porter l'identité (id) côté client.
    Comment ça marche: payload minimal {sub, exp}, signé HS256.
    Résultat attendu: chaîne JWT.
    """
    exp = datetime.now(timezone.utc) + (expires_delta or timedelta(hours=settings.jwt_exp_hours))
    to_encode = {"sub": subject, "exp": int(exp.timestamp())}
    return jwt.encode(to_encode, settings.secret_key, algorithm="HS256")


http_bearer = HTTPBearer(auto_error=False)


def get_current_user(
    creds: HTTPAuthorizationCredentials | None = Depends(http_bearer),
    db: Session = Depends(get_db),
) -> User:
    """Récupère l'utilisateur courant à partir du token.

    A quoi ça sert: protéger les endpoints privés.
    Comment ça marche: on lit l'entête Authorization Bearer, on vérifie
    la signature et on charge l'utilisateur en base.
    Résultat attendu: un objet User (ou 401 en cas d'erreur).
    """
    if not creds or not creds.scheme.lower() == "bearer":
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Missing credentials")
    token = creds.credentials
    try:
        payload = jwt.decode(token, settings.secret_key, algorithms=["HS256"])
        user_id = int(payload.get("sub"))
    except (JWTError, ValueError, TypeError):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token")
    user = db.get(User, user_id)
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="User not found")
    return user


def require_admin(user: User = Depends(get_current_user)) -> User:
    """Vérifie que l'utilisateur courant est ADMIN (sinon 403)."""
    if user.role != "ADMIN":
        raise HTTPException(status_code=403, detail="Admin only")
    return user
