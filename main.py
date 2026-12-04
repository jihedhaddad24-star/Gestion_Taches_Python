
taches = []

while True:
    print("\n=== GESTION DES TACHES ===")
    print("1. Ajouter une tâche")
    print("2. Afficher les tâches")
    print("3. Rechercher une tâche")
    print("4. Modifier une tâche")
    print("5. Supprimer une tâche")
    print("6. Marquer comme terminée")
    print("0. Quitter")

    choix = input("Votre choix : ")

    if choix == "1":
        titre = input("Titre de la tâche : ")

        if titre.strip() == "":
            print("Erreur : le titre ne peut pas être vide.")
        else:
            taches.append({
                "titre": titre,
                "terminee": False
            })
            print("Tâche ajoutée avec succès.")

    elif choix == "2":
        if len(taches) == 0:
            print("Aucune tâche disponible.")
        else:
            for i, tache in enumerate(taches, start=1):
                etat = "Terminée" if tache["terminee"] else "À faire"
                print(i, "-", tache["titre"], "|", etat)

    elif choix == "3":
        mot_cle = input("Mot-clé : ")
        trouve = False

        for i, tache in enumerate(taches, start=1):
            if mot_cle.lower() in tache["titre"].lower():
                etat = "Terminée" if tache["terminee"] else "À faire"
                print(i, "-", tache["titre"], "|", etat)
                trouve = True

        if not trouve:
            print("Aucune tâche trouvée.")

    elif choix == "4":
        if len(taches) == 0:
            print("Aucune tâche disponible.")
        else:
            try:
                numero = int(input("Numéro de la tâche à modifier : "))

                if 1 <= numero <= len(taches):
                    nouveau_titre = input("Nouveau titre : ")

                    if nouveau_titre.strip() == "":
                        print("Erreur : le titre ne peut pas être vide.")
                    else:
                        taches[numero - 1]["titre"] = nouveau_titre
                        print("Tâche modifiée avec succès.")
                else:
                    print("Numéro de tâche invalide.")

            except ValueError:
                print("Veuillez saisir un numéro valide.")

    elif choix == "5":
        if len(taches) == 0:
            print("Aucune tâche disponible.")
        else:
            try:
                numero = int(input("Numéro de la tâche à supprimer : "))

                if 1 <= numero <= len(taches):
                    confirmation = input("Confirmer la suppression ? (oui/non) ")

                    if confirmation.lower() == "oui":
                        taches.pop(numero - 1)
                        print("Tâche supprimée avec succès.")
                    else:
                        print("Suppression annulée.")
                else:
                    print("Numéro de tâche invalide.")

            except ValueError:
                print("Veuillez saisir un numéro valide.")

    elif choix == "6":
        if len(taches) == 0:
            print("Aucune tâche disponible.")
        else:
            try:
                numero = int(input("Numéro de la tâche terminée : "))

                if 1 <= numero <= len(taches):
                    taches[numero - 1]["terminee"] = True
                    print("Tâche marquée comme terminée.")
                else:
                    print("Numéro de tâche invalide.")

            except ValueError:
                print("Veuillez saisir un numéro valide.")

    elif choix == "0":
        print("Merci d'avoir utilisé notre application !")
        break

    else:
        print("Choix invalide.")
