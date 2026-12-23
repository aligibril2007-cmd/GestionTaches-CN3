# Fonctions de gestion des tâches

def ajouter_tache(taches, titre):
    """Ajoute une tâche non terminée à la liste."""
    titre = titre.strip()
    if titre == "":
        return False
    taches.append({"titre": titre, "faite": False})
    return True


def afficher_taches(taches):
    """Affiche la liste des tâches avec leur numéro et leur état."""
    if len(taches) == 0:
        print("Aucune tâche pour le moment.")
        return
    for i, tache in enumerate(taches, start=1):
        case = "[x]" if tache["faite"] else "[ ]"
        print(f"{i}. {case} {tache['titre']}")


def terminer_tache(taches, numero):
    """Marque la tâche n° numero comme faite."""
    if 1 <= numero <= len(taches):
        taches[numero - 1]["faite"] = True
        return True
    return False


def supprimer_tache(taches, numero):
    """Supprime la tâche n° numero."""
    if 1 <= numero <= len(taches):
        taches.pop(numero - 1)
        return True
    return False
