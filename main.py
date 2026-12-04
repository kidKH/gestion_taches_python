def afficher_menu():
    print("\n=== GESTION DES TÂCHES ===")
    print("1. Ajouter une tâche      2. Afficher         3. Rechercher")
    print("4. Modifier une tâche     5. Supprimer        6. Marquer terminée")
    print("0. Quitter")


def ajouter_tache(taches):
    titre = input("Titre de la tâche : ").strip()
    if titre == "":
        print("Erreur : le titre ne peut pas être vide.")
    else:
        taches.append({"titre": titre, "terminee": False})
        print("Tâche ajoutée avec succès.")


def afficher_taches(taches):
    if len(taches) == 0:
        print("Aucune tâche enregistrée pour le moment.")
    else:
        print("\n--- Liste des tâches ---")
        for i, tache in enumerate(taches, start=1):
            etat = "Terminée" if tache["terminee"] else "À faire"
            print(f"{i}. {tache['titre']} [{etat}]")


def rechercher_tache(taches):
    if len(taches) == 0:
        print("La liste est vide, rien à rechercher.")
        return
    mot_cle = input("Entrez un mot-clé : ").strip().lower()
    if mot_cle == "":
        print("Erreur : le mot-clé ne peut pas être vide.")
        return
    trouve = False
    print("\n--- Résultats de recherche ---")
    for i, tache in enumerate(taches, start=1):
        if mot_cle in tache["titre"].lower():
            etat = "Terminée" if tache["terminee"] else "À faire"
            print(f"{i}. {tache['titre']} [{etat}]")
            trouve = True
    if not trouve:
        print("Aucune tâche ne correspond à ce mot-clé.")


def modifier_tache(taches):
    if len(taches) == 0:
        print("Aucune tâche à modifier.")
        return
    afficher_taches(taches)
    saisie = input("Numéro de la tâche à modifier : ").strip()
    if not saisie.isdigit():
        print("Erreur : veuillez entrer un numéro valide.")
        return
    numero = int(saisie)
    if numero < 1 or numero > len(taches):
        print("Erreur : ce numéro de tâche n'existe pas.")
        return
    nouveau_titre = input("Nouveau titre de la tâche : ").strip()
    if nouveau_titre == "":
        print("Erreur : le titre ne peut pas être vide.")
        return
    taches[numero - 1]["titre"] = nouveau_titre
    print("Tâche modifiée avec succès.")


def supprimer_tache(taches):
    if len(taches) == 0:
        print("Aucune tâche à supprimer.")
        return
    afficher_taches(taches)
    saisie = input("Numéro de la tâche à supprimer : ").strip()
    if not saisie.isdigit():
        print("Erreur : veuillez entrer un numéro valide.")
        return
    numero = int(saisie)
    if numero < 1 or numero > len(taches):
        print("Erreur : ce numéro de tâche n'existe pas.")
        return
    confirmation = input(
        f"Confirmer la suppression de '{taches[numero - 1]['titre']}' (o/n) ? "
    ).strip().lower()
    if confirmation == "o":
        taches.pop(numero - 1)
        print("Tâche supprimée avec succès.")
    else:
        print("Suppression annulée.")


def marquer_tache_terminee(taches):
    if len(taches) == 0:
        print("Aucune tâche disponible.")
        return
    afficher_taches(taches)
    saisie = input("Numéro de la tâche à marquer comme terminée : ").strip()
    if not saisie.isdigit():
        print("Erreur : veuillez entrer un numéro valide.")
        return
    numero = int(saisie)
    if numero < 1 or numero > len(taches):
        print("Erreur : ce numéro de tâche n'existe pas.")
        return
    taches[numero - 1]["terminee"] = True
    print("Tâche marquée comme terminée.")


def main():
    taches = []
    while True:
        afficher_menu()
        choix = input("Votre choix : ").strip()
        if choix == "1":
            ajouter_tache(taches)
        elif choix == "2":
            afficher_taches(taches)
        elif choix == "3":
            rechercher_tache(taches)
        elif choix == "4":
            modifier_tache(taches)
        elif choix == "5":
            supprimer_tache(taches)
        elif choix == "6":
            marquer_tache_terminee(taches)
        elif choix == "0":
            print("Fermeture du programme. À bientôt !")
            break
        else:
            print("Erreur : choix invalide. Veuillez entrer 1, 2, 3, 4, 5, 6 ou 0.")


if __name__ == "__main__":
    main()