"""
Gestion des tâches quotidiennes - Application console (Partie 2)
Fonctionnalités : ajouter, afficher, rechercher, modifier,
marquer comme terminée, sauvegarde JSON.
"""

import json

FICHIER = "taches.json"

# Liste de dictionnaires : {"titre": "...", "terminee": False}
# Le numéro d'une tâche = sa position dans la liste + 1.
taches = []


def sauvegarder():
    """Enregistre la liste des tâches dans un fichier JSON."""
    try:
        with open(FICHIER, "w", encoding="utf-8") as f:
            json.dump(taches, f, ensure_ascii=False, indent=2)
    except OSError:
        print("Erreur : impossible d'enregistrer le fichier.")


def charger():
    """Recharge les tâches depuis le fichier JSON (s'il existe)."""
    try:
        with open(FICHIER, "r", encoding="utf-8") as f:
            donnees = json.load(f)
        for t in donnees:
            taches.append({"titre": t["titre"], "terminee": t["terminee"]})
    except FileNotFoundError:
        pass  # premier lancement : pas encore de fichier
    except (json.JSONDecodeError, KeyError, TypeError):
        print("Avertissement : fichier de sauvegarde illisible, liste vide.")


def etat(tache):
    """Retourne « Terminée » ou « À faire » selon l'état de la tâche."""
    if tache["terminee"]:
        return "Terminée"
    return "À faire"


def demander_numero():
    """Demande un numéro de tâche. Retourne l'indice, ou None si invalide."""
    if len(taches) == 0:
        print("Aucune tâche dans la liste.")
        return None

    saisie = input("Numéro de la tâche : ").strip()
    if not saisie.isdigit():
        print("Erreur : veuillez saisir un nombre.")
        return None

    numero = int(saisie)
    if numero < 1 or numero > len(taches):
        print(f"Erreur : la tâche n°{numero} n'existe pas "
              f"(choisir entre 1 et {len(taches)}).")
        return None

    return numero - 1


def afficher_menu():
    """Affiche le menu principal."""
    print()
    print("=== GESTION DES TÂCHES ===")
    print("1. Ajouter une tâche   2. Afficher   3. Rechercher")
    print("4. Modifier   5. Marquer comme terminée  6.supprimer   0. Quitter")


def afficher_taches():
    """Affiche toutes les tâches avec leur numéro et leur état."""
    if len(taches) == 0:
        print("Aucune tâche dans la liste.")
    else:
        print("--- Liste des tâches ---")
        for i in range(len(taches)):
            print(f"{i + 1}. [{etat(taches[i])}] {taches[i]['titre']}")
        print(f"Total : {len(taches)} tâche(s)")


def ajouter_tache():
    """Demande un titre et l'ajoute à la liste (refuse une saisie vide)."""
    titre = input("Titre de la tâche : ").strip()
    if titre == "":
        print("Erreur : le titre ne peut pas être vide.")
    else:
        taches.append({"titre": titre, "terminee": False})
        sauvegarder()
        print("Tâche ajoutée avec succès.")


def rechercher_tache():
    """Affiche les tâches dont le titre contient le mot-clé saisi."""
    mot_cle = input("Mot-clé à rechercher : ").strip().lower()
    if mot_cle == "":
        print("Erreur : le mot-clé ne peut pas être vide.")
        return

    trouve = False
    for i in range(len(taches)):
        if mot_cle in taches[i]["titre"].lower():
            if not trouve:
                print("--- Résultats de la recherche ---")
                trouve = True
            print(f"{i + 1}. [{etat(taches[i])}] {taches[i]['titre']}")

    if not trouve:
        print("Aucune tâche ne correspond à ce mot-clé.")


def modifier_tache():
    """Choisit une tâche par son numéro et remplace son titre."""
    afficher_taches()
    indice = demander_numero()
    if indice is None:
        return

    nouveau_titre = input("Nouveau titre : ").strip()
    if nouveau_titre == "":
        print("Erreur : le titre ne peut pas être vide.")
    else:
        taches[indice]["titre"] = nouveau_titre
        sauvegarder()
        print("Tâche modifiée avec succès.")

def supprimer_tache():
    """Choisit une tâche par son numéro, confirme, puis la retire."""
    afficher_taches()
    indice = demander_numero()
    if indice is None:
        return

    titre = taches[indice]["titre"]
    confirmation = input(f"Supprimer « {titre} » ? (o/n) : ").strip().lower()
    if confirmation == "o":
        taches.pop(indice)
        sauvegarder()
        print("Tâche supprimée.")
    else:
        print("Suppression annulée.")        


def terminer_tache():
    """Marque une tâche comme terminée."""
    afficher_taches()
    indice = demander_numero()
    if indice is None:
        return

    if taches[indice]["terminee"]:
        print("Cette tâche est déjà terminée.")
    else:
        taches[indice]["terminee"] = True
        sauvegarder()
        print("Tâche marquée comme terminée.")


def main():
    """Boucle principale du programme."""
    charger()
    continuer = True
    while continuer:
        afficher_menu()
        choix = input("Votre choix : ").strip()

        if choix == "1":
            ajouter_tache()
        elif choix == "2":
            afficher_taches()
        elif choix == "3":
            rechercher_tache()
        elif choix == "4":
            modifier_tache()
        elif choix == "5":
            terminer_tache()
        elif choix == "6":
            supprimer_tache()    
        elif choix == "0":
            print("Au revoir !")
            continuer = False
        else:
            print("Erreur : option invalide. Veuillez choisir entre 0 et 5.")


main()