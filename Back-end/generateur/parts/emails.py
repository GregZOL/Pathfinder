# parts/emails.py
"""Création d’adresses mail de manière naïve mais suffisante pour un mock."""

import random
from typing import Optional

from config import CORPORATE_DOMAIN_PROB
from utils.bridges import EMAIL_PROVIDERS
from utils.core import slugify_ascii


def make_email(first: str, last: str, company: Optional[str] = None) -> str:
    """Construit une adresse e-mail simple à partir du prénom et du nom."""

    prenom_simple = slugify_ascii(first).replace("-", "")
    nom_simple = slugify_ascii(last).replace("-", "")
    partie_locale = f"{prenom_simple}.{nom_simple}"

    if company and random.random() < CORPORATE_DOMAIN_PROB:
        entreprise_simplifiee = slugify_ascii(company).replace("-", "")
        domaine = f"{entreprise_simplifiee}.com" if entreprise_simplifiee else random.choice(EMAIL_PROVIDERS)
    else:
        domaine = random.choice(EMAIL_PROVIDERS)

    return f"{partie_locale}@{domaine}"
