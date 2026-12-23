# Sauvegarde et chargement des tâches dans un fichier JSON
import json
import os

FICHIER = "taches.json"


def charger(fichier=FICHIER):
    """Lit les tâches depuis le fichier (liste vide s'il n'existe pas)."""
    if not os.path.exists(fichier):
        return []
    with open(fichier, "r", encoding="utf-8") as f:
        return json.load(f)


def sauvegarder(taches, fichier=FICHIER):
    """Écrit les tâches dans le fichier."""
    with open(fichier, "w", encoding="utf-8") as f:
        json.dump(taches, f, ensure_ascii=False, indent=2)
