# Codes d'erreur Pathfinder

Les réponses d'erreur suivent le format JSON:
```
{
  "code": "XXX-YYY",
  "message": "…",
  "hint": "…",
  "context": { … }  # optionnel
}
```

## Authentification
- `AUTH-EMAIL` : email déjà utilisé.
- `AUTH-LOGIN` : identifiants invalides.

## Administration
- `ADMIN-ONLY` : endpoint réservé aux administrateurs.
- `ADMIN-EXISTS` : un administrateur existe déjà.

## Paiement
- `PAY-INVALID` : montant <= 0.

## Plans
- `PLAN-404` : occupation introuvable / plan introuvable.
- `PLAN-403` : code bêta invalide.
- `PLAN-LOCKED` : plan verrouillé (non déverrouillé).

## Catalogue
- `CAT-LIST` : erreur lors de la lecture du catalogue.
- `CAT-404` : occupation introuvable.

## Assessments (MBTI)
- `ASMT-QUEST-IO` : fichier questions introuvable.
- `ASMT-QUEST-FMT` : questions mal formées.
- `ASMT-QUEST-EMPTY` : aucune question disponible.
- `ASMT-EMPTY` : aucune réponse fournie.
- `ASMT-RANGE` : valeurs hors plage [-2..+2].

## Analyse
- `ANALYSIS-BAD-INPUT` : payload invalide (MBTI, intérêts, forces).
- `ANALYSIS-NO-DATA` : profils de référence indisponibles ou mal formés.

## Serveur
- `SRV-500` : erreur non gérée.

Toutes les routes utilisent `app.utils.error_codes.ErrorCode` et `app.utils.error_handling.err` pour générer ces réponses.
