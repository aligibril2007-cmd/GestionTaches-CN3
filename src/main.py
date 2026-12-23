# Programme principal : menu du gestionnaire de tâches
from taches import ajouter_tache, afficher_taches, terminer_tache, supprimer_tache
from sauvegarde import charger, sauvegarder


def lire_numero(message):
    try:
        return int(input(message))
    except ValueError:
        return -1


def main():
    taches = charger()
    while True:
        print("\n=== Gestionnaire de tâches ===")
        print("1. Afficher les tâches")
        print("2. Ajouter une tâche")
        print("3. Marquer une tâche comme faite")
        print("4. Supprimer une tâche")
        print("5. Quitter")
        choix = input("Votre choix : ")

        if choix == "1":
            afficher_taches(taches)
        elif choix == "2":
            if ajouter_tache(taches, input("Titre de la tâche : ")):
                print("Tâche ajoutée.")
            else:
                print("Le titre ne peut pas être vide.")
        elif choix == "3":
            afficher_taches(taches)
            if terminer_tache(taches, lire_numero("Numéro : ")):
                print("Tâche marquée comme faite.")
            else:
                print("Numéro invalide.")
        elif choix == "4":
            afficher_taches(taches)
            if supprimer_tache(taches, lire_numero("Numéro : ")):
                print("Tâche supprimée.")
            else:
                print("Numéro invalide.")
        elif choix == "5":
            print("Au revoir !")
            break
        else:
            print("Choix invalide.")
        sauvegarder(taches)


if __name__ == "__main__":
    main()
