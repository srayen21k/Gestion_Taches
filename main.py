taches = []
print("Gestion des tâches ")
while True:
    print("\n=== GESTION DES TACHES ===")
    print("1. Ajouter une tâche")
    print("2. Afficher les tâches")
    print("3. Rechercher une tâche")
    print("0. Quitter")

    choix = input("Votre choix : ")

    if choix == "1":
        titre = input("Titre : ").strip()
        if titre:
            taches.append(titre)
            print("Tâche ajoutée.")
        else:
            print("Erreur : titre vide.")

    elif choix == "2":
        if not taches:
            print("Aucune tâche.")
        else:
            for i, tache in enumerate(taches, start=1):
                print(f"{i}. {tache}")
        print("Nombre total de tâches :", len(taches))

    elif choix == "3":
        mot = input("Mot-clé : ").lower()
        trouve = False
        for i, tache in enumerate(taches, start=1):
            if mot in tache.lower():
                print(f"{i}. {tache}")
                trouve = True
        if not trouve:
            print("Aucune tâche trouvée.")

    elif choix == "0":
        print("Au revoir !")
        break

    else:
        print("Choix invalide.")