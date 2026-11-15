def afficher_menu():
    print("\n=== GESTION DES TÂCHES ===")
    print("1. Ajouter une tâche   2. Afficher   3. Rechercher   0. Quitter")

def ajouter_tache(taches):
    titre = input("Titre de la tâche : ").strip()
    if titre == "":
        print("Erreur : le titre ne peut pas être vide.")
    else:
        taches.append(titre)
        print("Tâche ajoutée avec succès.")

def afficher_taches(taches):
    if len(taches) == 0:
        print("Aucune tâche enregistrée pour le moment.")
    else:
        print("\n--- Liste des tâches ---")
        for i, tache in enumerate(taches, start=1):
            print(f"{i}. {tache}")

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
        if mot_cle in tache.lower():
            print(f"{i}. {tache}")
            trouve = True
    if not trouve:
        print("Aucune tâche ne correspond à ce mot-clé.")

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
        elif choix == "0":
            print("Fermeture du programme. À bientôt !")
            break
        else:
            print("Erreur : choix invalide. Veuillez entrer 1, 2, 3 ou 0.")

if __name__ == "__main__":
    main()


