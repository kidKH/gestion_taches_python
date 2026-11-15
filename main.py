taches = []

while True:
    print("\n=== GESTION DES TÂCHES ===")
    print("1. Ajouter une tâche   2. Afficher   3. Rechercher   0. Quitter")
    choix = input("Votre choix : ")

    if choix == "1":
        titre = input("Titre de la tâche : ").strip()
        if titre == "":
            print("Erreur : le titre de la tâche ne peut pas être vide.")
        else:
            taches.append(titre)
            print("Tâche ajoutée avec succès.")
    elif choix == "0":
        print("Au revoir !")
        break
    else:
        print("Option invalide. Veuillez réessayer.")



