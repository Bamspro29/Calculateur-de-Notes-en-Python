def obtenir_notes():
    """
    Invite l'utilisateur à entrer une liste de notes séparées par des virgules.
    Valide les entrées pour s'assurer qu'elles sont numériques et entre 0 et 20.
    Retourne une liste de floats (notes).
    """

    while True:
        try:
            saisie = input("Entrez les notes séparées par des virgules : ")
            elements = saisie.split(",")

            notes = []
            for e in elements:
                note = float(e.strip())
                if 0 <= note <= 20:
                    notes.append(note)
                else:
                    raise ValueError
            return notes

        except ValueError:
            print(" Erreur : veuillez entrer uniquement des nombres entre 0 et 20.")


def traiter_notes(notes):
    """
    Calcule la moyenne, détermine la mention et le statut de validation.
    Args:
        notes (list): Liste des notes (floats) à traiter.
    Returns:
        tuple: (moyenne_arrondie, mention, statut_validation)
    """

    moyenne = sum(notes) / len(notes)
    moyenne_arrondie = round(moyenne, 2)

    # Détermination de la mention
    if moyenne_arrondie > 16:
        mention = "Très Bien (TB)"
        statut = "Validé"
    elif moyenne_arrondie > 14:
        mention = "Bien (B)"
        statut = "Validé"
    elif moyenne_arrondie > 12:
        mention = "Assez Bien (AB)"
        statut = "Validé"
    elif moyenne_arrondie > 10:
        mention = "Passable (P)"
        statut = "Validé"
    else:
        mention = "Insuffisant (I)"
        statut = "Non Validé"

    return moyenne_arrondie, mention, statut


def afficher_resultats(moyenne, mention, statut_validation):
    """
    Affiche la moyenne, la mention et le statut de validation de l'apprenant.
    """
    print("\n=====  RÉSULTATS =====")
    print(f"Moyenne : {moyenne}/20")
    print(f"Mention : {mention}")
    print(f"Statut : {statut_validation}")
    print("========================\n")


def main():
    print("=== CALCULATEUR DE NOTES ===")
    notes = obtenir_notes()
    moyenne, mention, statut = traiter_notes(notes)
    afficher_resultats(moyenne, mention, statut)


# Lancement du programme
if __name__ == "__main__":
    main()
