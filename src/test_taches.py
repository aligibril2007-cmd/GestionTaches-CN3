# Tests simples des fonctions (lancer : python test_taches.py)
from taches import ajouter_tache, terminer_tache, supprimer_tache

taches = []
assert ajouter_tache(taches, "Réviser Git") is True
assert ajouter_tache(taches, "   ") is False
assert len(taches) == 1
assert terminer_tache(taches, 1) is True
assert taches[0]["faite"] is True
assert terminer_tache(taches, 5) is False
assert supprimer_tache(taches, 1) is True
assert taches == []
print("Tous les tests sont passés.")
