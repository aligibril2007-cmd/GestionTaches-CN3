# Gestionnaire de tâches en Python

Auteur : MOKRANI Ali

## Contexte
Projet réalisé dans le cadre du TP « Utiliser GitHub pour gérer et suivre un projet informatique » (Culture Numérique 3, EPF). Le développement a été suivi avec Git et GitHub, étape par étape.

## Objectifs
- Écrire un petit programme Python utile et fonctionnel.
- Utiliser Git pour enregistrer chaque étape du développement (commits).
- Publier et sauvegarder le projet sur GitHub.

## Fonctionnalités réalisées
- Afficher la liste des tâches.
- Ajouter une tâche.
- Marquer une tâche comme faite.
- Supprimer une tâche.
- Sauvegarde automatique des tâches dans un fichier `taches.json`.
- Tests simples des fonctions (`test_taches.py`).

## Technologies utilisées
- Python 3 (bibliothèques standard `json` et `os`)
- Git et GitHub
- VS Code

## Structure du projet
```
GestionTaches-CN3/
├── README.md
├── .gitignore
└── src/
    ├── main.py          # menu principal (point d'entrée)
    ├── taches.py        # fonctions : ajouter, afficher, terminer, supprimer
    ├── sauvegarde.py    # lecture et écriture du fichier taches.json
    └── test_taches.py   # tests des fonctions
```

## Comment ouvrir et exécuter le projet
Prérequis : Python 3.8 ou plus récent (aucune bibliothèque à installer).

1. Récupérer le projet :
```
git clone https://github.com/aligibril2007-cmd/GestionTaches-CN3.git
cd GestionTaches-CN3
```
2. Lancer le programme :
```
python src/main.py
```
3. Utiliser le menu en tapant le numéro du choix (1 à 5). Les tâches sont enregistrées automatiquement dans `taches.json`.
4. Lancer les tests :
```
python src/test_taches.py
```
Le message « Tous les tests sont passés. » doit s'afficher.

On peut aussi ouvrir le dossier dans VS Code et exécuter `src/main.py` avec le bouton « Run ».
