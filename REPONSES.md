TP 2 · Réponses
Binôme : ALLIER Esteban & RICHER Anthony

Question 1
Que se passe-t-il si l'on modifie models.py sans lancer makemigrations ? Et si l'on oublie seulementmi grate ?

Si on modifie models.py sans lancer makemigration et qu'on lance la phase de test alors nos modification ne seront pas prise en compte et nous seront toujours sur l'ancienne version et si on oublie migrate aussi

Question 2
Vous avez empêché la suppression d'une catégorie utilisée. Que se serait-il passé avec CASCADE ?

Avec CASCADE on obtien une erreur car cela n'empeche pas la supression mais aide simplement a suprimer pour faire une suppresion en chaine 

Question 3
Quelles vues avez-vous dû modifier pour passer à la base de données ? Pourquoi si peu ?

La vue modiifer est la vue API_detail et API_liste 

Question 4
Retirez select_related de filtrer et relancez les tests de la partie B. Combien de requêtes l'API exécute-t-elle pour 9 matériels ? Expliquez ce nombre

Pour 9 materiel  sans le select on obtient 10 requete 1 pour tout les items et 9 autres pour chaque item 

Question 5
À quel moment la requête de filtrer() part-elle vers la base ?

Au moment où on veut imprimer, retourner le resultats, parcourir.

Question 6
La contrainte de C.2 est dans la base. Pourquoi ne pas se contenter de vérifier dans la vue ?

Car si on créer la contrainte dans la vue et qu'on créer une reservation en mode admin, la contrainte n'aura pas été verifié

Question 7
Pourquoi une contrainte de ce type ne peut-elle pas interdire deux réservations qui se chevauchent ?

Car CheckCOnstriant verifie les valeurs d'une seule ligne donc elle ne compare pas plusieurs lignes.

Question 8
L'administration remplace-t-elle le site pour les étudiants qui réservent ? Pour qui est-elle faite ?

Non elle ne la remplace pas, car le mode admin est seulement pour ceux qui gère le site, les autres passeront pas le site

Question 9
Question 10
Question 11