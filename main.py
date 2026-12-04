"""
Gestion des tâches quotidiennes - Application console (Partie 1)
Fonctionnalités : ajouter, afficher, rechercher une tâche.
"""

# Liste qui contient les titres des tâches.
# Le numéro d'une tâche = sa position dans la liste + 1.
taches = []


def afficher_menu():
    """Affiche le menu principal."""
    print()
    print("=== GESTION DES TÂCHES ===")
    print("1. Ajouter une tâche   2. Afficher   3. Rechercher  4. Supprimer 5.Modifier  0. Quitter")
   

def afficher_taches():
    """Affiche toutes les tâches avec leur numéro."""
    if len(taches) == 0:
        print("Aucune tâche dans la liste.")
    else:
        print("--- Liste des tâches ---")
        for i in range(len(taches)):
            print(f"{i + 1}. {taches[i]}")
        print(f"Total : {len(taches)} tâche(s)")   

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


def ajouter_tache():
    """Demande un titre et l'ajoute à la liste (refuse une saisie vide)."""
    titre = input("Titre de la tâche : ").strip()
    if titre == "":
        print("Erreur : le titre ne peut pas être vide.")
    else:
        taches.append(titre)
        print("Tâche ajoutée avec succès.")



def rechercher_tache():
    """Affiche les tâches dont le titre contient le mot-clé saisi."""
    mot_cle = input("Mot-clé à rechercher : ").strip().lower()
    if mot_cle == "":
        print("Erreur : le mot-clé ne peut pas être vide.")
        return

    trouve = False
    for i in range(len(taches)):
        if mot_cle in taches[i].lower():
            if not trouve:
                print("--- Résultats de la recherche ---")
                trouve = True
            print(f"{i + 1}. {taches[i]}")

    if not trouve:
        print("Aucune tâche ne correspond à ce mot-clé.")
        def supprimer_tache():
    """Choisit une tâche par son numéro, demande confirmation puis la retire."""
    if len(taches) == 0:
        print("Aucune tâche à supprimer.")
        return

    afficher_taches()
    saisie = input("Numéro de la tâche à supprimer : ").strip()

    # Vérifier que la saisie est bien un nombre entier
    if not saisie.isdigit():
        print("Erreur : veuillez saisir un numéro valide.")
        return

    numero = int(saisie)

    # Vérifier que le numéro existe dans la liste
    if numero < 1 or numero > len(taches):
        print(f"Erreur : le numéro doit être compris entre 1 et {len(taches)}.")
        return

    titre = taches[numero - 1]
    confirmation = input(f"Supprimer la tâche « {titre} » ? (o/n) : ").strip().lower()

    if confirmation == "o":
        taches.pop(numero - 1)
        print("Tâche supprimée avec succès.")
    else:
        print("Suppression annulée.")
def supprimer_tache():
    """Choisit une tâche par son numéro, demande confirmation puis la retire."""
    if len(taches) == 0:
        print("Aucune tâche à supprimer.")
        return

    afficher_taches()
    saisie = input("Numéro de la tâche à supprimer : ").strip()

    # Vérifier que la saisie est bien un nombre entier
    if not saisie.isdigit():
        print("Erreur : veuillez saisir un numéro valide.")
        return

    numero = int(saisie)

    # Vérifier que le numéro existe dans la liste
    if numero < 1 or numero > len(taches):
        print(f"Erreur : le numéro doit être compris entre 1 et {len(taches)}.")
        return

    titre = taches[numero - 1]
    confirmation = input(f"Supprimer la tâche « {titre} » ? (o/n) : ").strip().lower()

    if confirmation == "o":
        taches.pop(numero - 1)
        print("Tâche supprimée avec succès.")
    else:
        print("Suppression annulée.")


def main():
    """Boucle principale du programme."""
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
            supprimer_tache()
        elif choix =="5":
            modifier_tache()    
        elif choix == "0":
            print("Au revoir !")
            continuer = False
        else:
            print("Erreur : option invalide. Veuillez choisir 0, 1, 2 ou 3.")


main()
