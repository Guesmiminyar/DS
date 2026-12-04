# ==== Gestion des taches ====
# projet fil rouge du module Outils collaboratifs avec Git/GitHub(licence big data et analyse des donnees,S1)
# =====Presentation=====:
**Nom du TP:DS**
# ==============================
Application Python en console qui permet de gerer une liste de taches.Elle propose un menu simple avec les fonctionnalites suivantes:
   . Ajouter une tache
   . Afficher toutes les taches
   . Rechercher une tache par mot-clé
   . Quitter l'application

Les etpaes du projet fil rouge(DS):
Aprés la creaction d'un projet python qui nous permet d'ajouter,afficher et rechercher les taches et l'enregitrer dans le dossier du projet,j'ai fais les etapes suivantes:
1) c ~/(nom du chemain):c'est le chemain ou se trouve le dossier qu'on va travailler avec.
2) pwd: pour verifier le dossier courant
3) git init:pour transformer le dossier existant en depot git
4) git status: pour me montrer ce qui a change dans mon projet et ce qui est pret a etre sauvegarde
5) git add nom de fichier.type de fichier:prepare les changement pour le prochain commit
6) git status:pour verifier qu'on a ajouter le fichier qu'on va travailler avec
7) git commit -m "message":pour ecrire le message direct dans le commande,sans ouvrir l'editeur.Transforme la zone de staging en histourique Git 
8) la creation du new repository sur GitHub
9) coppilage d'URL
10) git remote add origin URL:relie mon depot local(Git bash) a un depot distant(GitHub)
11) git remote -v:la verification du l'URL apres avoir ajoute origin 
12) git branch -M main:pour avoir une branche principale nommee main
13) changement dans le code du projet et puis l'enregistrer
14) git status:pour verifier qu'il y a un changement dans le programme
15) git add nom du fichier.type de fichier:prepare les changement pour le prochain commit
16) git commit -m "message":pour ecrire le message direct dans le commande,sans ouvrir l'editeur.Transforme la zone de staging en histourique Git 
17) git push:publier les commits locaux vers le depot distant
18) verification de l'actualisation du page GitHub pour confirmer le sauvgarde du mise a jour  
19) creation le README.md avec le VS code pour presenter le projet,expliquer comment lancer l'app et decrire les commandes Git utilises
20) git add README.md:
21) git commit _m "Ajout du README"
22) git push 
23) verification de l'actualisation du page GitHub pour confirmer la creation du fichier README





Gestion des tâches quotidiennes

Application Python en mode console qui permet de gérer une liste de tâches quotidiennes. Chaque tâche est identifiée par un numéro et possède un titre. Tout le code se trouve dans un seul fichier : main.py.

Fonctionnalités
Menu	Description
1 – Ajouter une tâche	Demande le titre, refuse une saisie vide, ajoute la tâche à la liste.
2 – Afficher les tâches	Affiche toutes les tâches avec leur numéro (message si la liste est vide).
3 – Rechercher une tâche	Demande un mot-clé et affiche les tâches dont le titre le contient (sans tenir compte des majuscules).
0 – Quitter	Ferme le programme. Toute autre option affiche un message d'erreur.
Étapes réalisées
Création de la liste taches pour stocker les titres.
Création des fonctions afficher_menu(), ajouter_tache(), afficher_taches() et rechercher_tache().
Création de la boucle while principale dans la fonction main() avec les conditions if / elif / else.
Gestion des erreurs : titre vide, mot-clé vide, option de menu invalide.
Tests manuels de chaque option du menu.
Exécution (VS Code)
Ouvrir le dossier du projet dans VS Code.
Ouvrir le fichier main.py.
Cliquer sur le bouton « Run Python File » (icône ▶ en haut à droite de l'éditeur).
Utiliser le menu dans le terminal intégré en saisissant le numéro de l'option puis Entrée.
Exemple
=== GESTION DES TÂCHES ===
1. Ajouter une tâche   2. Afficher   3. Rechercher   0. Quitter
Votre choix : 1
Titre de la tâche : Réviser Python
Tâche ajoutée avec succès.
Prérequis
Python 3 installé
VS Code avec l'extension Python



