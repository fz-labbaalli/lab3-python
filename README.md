# Opérateurs et logique booléenne (Lab 3)

## Objectif

Utiliser les opérateurs de Python, puis calculer le prix payé par un client selon son profil.

## Démarrer

Avec Python 3.8 ou plus :

1. `python lab3_operations.py` pour les démonstrations.
2. `python mini_reduction.py` pour le calcul de remise.

## Comment la remise est calculée

```mermaid
flowchart LR
    S[Saisie] --> V{Valide ?}
    V -- non --> M[Message]
    V -- oui --> D[Dictionnaire des remises]
    D --> C[Somme des remises] --> P[Prix final, minimum 0 €] --> T[Ticket]
```

- Étudiant : 10 % du prix de départ.
- Fidélité de 5 ans ou plus : 15 % du prix de départ.
- Prix au-dessus de 100 € : 5 € en moins.

## Exemple

![ticket](assets/mini_reduction.svg)

## Tests

`python -m unittest -v` parcourt les 7 scénarios suivants avec `subTest`.

| Prix | Étudiant | Années | Remise | Net |
|---:|:---:|---:|---:|---:|
| 80 | non | 0 | 0 | 80 |
| 80 | oui | 0 | 8 | 72 |
| 80 | non | 5 | 12 | 68 |
| 150 | non | 0 | 5 | 145 |
| 150 | oui | 5 | 42,50 | 107,50 |
| 100 | non | 4 | 0 | 100 |
| 101 | non | 0 | 5 | 96 |
