"""Authentification très simple (register, login, me).

A quoi ça sert:
- Avoir un flux d'inscription/connexion minimal pour tester le reste.

Comment ça marche:
- À l'inscription, on crée un user + profil vide et on renvoie un JWT.
- Au login, on vérifie le couple email/mot de passe et on renvoie un JWT.
- `/me` lit le JWT et renvoie les infos de base.

Résultat attendu:
- Des endpoints qui fonctionnent sans surprise pour un MVP.
"""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.security import create_access_token, get_password_hash, verify_password, get_current_user
from app.db.session import get_db
from app.db.models import User, UserProfile
from app.schemas.users import RegisterIn, LoginIn, TokenOut, UserOut
from app.utils.error_handling import err
from app.utils.error_codes import ErrorCode as EC


router = APIRouter()


@router.post("/register", response_model=TokenOut)
def register(inscription: RegisterIn, db: Session = Depends(get_db)):
    """Crée un utilisateur et renvoie un token JWT (accès)."""
    deja = db.query(User).filter(User.email == inscription.email).first()
    if deja:
        raise HTTPException(status_code=400, detail=err(EC.AUTH_EMAIL, "Email déjà utilisé", hint="Essayez un autre email"))
    user = User(email=inscription.email, password_hash=get_password_hash(inscription.password))
    db.add(user)
    db.flush()
    # Create minimal profile
    profile = UserProfile(user_id=user.id)
    db.add(profile)
    db.commit()
    db.refresh(user)
    token = create_access_token(subject=str(user.id))
    return {"access_token": token}


@router.post("/login", response_model=TokenOut)
def login(connexion: LoginIn, db: Session = Depends(get_db)):
    """Vérifie les identifiants et renvoie un token JWT."""
    user = db.query(User).filter(User.email == connexion.email).first()
    if not user or not verify_password(connexion.password, user.password_hash):
        raise HTTPException(status_code=401, detail=err(EC.AUTH_LOGIN, "Identifiants invalides", hint="Vérifiez email/mot de passe"))
    token = create_access_token(subject=str(user.id))
    return {"access_token": token}


@router.get("/me", response_model=UserOut)
def me(user: User = Depends(get_current_user)):
    """Retourne les infos de base de l'utilisateur courant."""
    return user
