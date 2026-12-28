from typing import Dict, Tuple

TRAIT: str = "-" * 34


def trouver_remises(montant: float, etudiant: bool,
                    annees: int) -> Dict[str, float]:
    remises: Dict[str, float] = {}
    if etudiant:
        remises["Étudiant (10 %)"] = montant * 0.10
    if annees >= 5:
        remises["Fidélité (15 %)"] = montant * 0.15
    if montant > 100:
        remises["Bonus plus de 100 €"] = 5.0
    return remises


def appliquer_remises(montant: float, etudiant: bool,
                      annees: int) -> Tuple[float, float]:
    cumul = sum(trouver_remises(montant, etudiant, annees).values())
    return cumul, max(montant - cumul, 0.0)


def ligne(titre: str, valeur: float) -> None:
    print("{:<22}{:>10.2f} €".format(titre, valeur))


def ticket(montant: float, etudiant: bool, annees: int) -> None:
    cumul, net = appliquer_remises(montant, etudiant, annees)
    print(TRAIT)
    ligne("Prix initial", montant)
    for titre, valeur in trouver_remises(montant, etudiant, annees).items():
        ligne(titre, -valeur)
    print(TRAIT)
    ligne("Réduction totale", cumul)
    ligne("PRIX FINAL", net)


def lire_client() -> Tuple[float, bool, int]:
    montant = float(input("Prix du produit (€) : ").strip().replace(",", "."))
    etudiant = input("Êtes-vous étudiant ? (o/n) ").strip().lower() == "o"
    annees = int(input("Fidélité (en années) : "))
    return montant, etudiant, annees


def main() -> None:
    print("=== Calcul de réduction ===")
    try:
        montant, etudiant, annees = lire_client()
    except ValueError:
        print("Saisie invalide, merci d'entrer un nombre.")
        return

    if montant <= 0 or annees < 0:
        print("Le prix doit être positif et la fidélité "
              "ne peut pas être négative.")
        return

    ticket(montant, etudiant, annees)


if __name__ == "__main__":
    main()
