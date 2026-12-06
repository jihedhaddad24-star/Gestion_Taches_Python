
import json
import os

# Liste des tâches
taches = []
FICHIER = "taches.json"


def sauvegarder_taches():
    """Sauvegarder les tâches dans un fichier JSON."""
    try:
        with open(FICHIER, "w", encoding="utf-8") as fichier:
            json.dump(taches, fichier, ensure_ascii=False, indent=4)
        print("Sauvegarde effectuée avec succès.")
    except OSError:
        print("Erreur : impossible de sauvegarder les tâches.")


def charger_taches():
    """Charger les tâches depuis le fichier JSON."""
    global taches

    if not os.path.exists(FICHIER):
        taches = []
        return

    try:
        with open(FICHIER, "r", encoding="utf-8") as fichier:
            donnees = json.load(fichier)

        if not isinstance(donnees, list):
            raise ValueError("Format JSON invalide.")

        for tache in donnees:
            if not isinstance(tache, dict):
                raise ValueError("Tâche invalide.")

            if not all(cle in tache for cle in
                       ["id", "titre", "description", "priorite"]):
                raise ValueError("Données manquantes.")

            if "terminee" not in tache:
                tache["terminee"] = False

        taches = donnees
        print("Les tâches ont été chargées avec succès.")

    except (json.JSONDecodeError, ValueError, OSError):
        taches = []
        print("Erreur : fichier absent, corrompu ou invalide.")
        print("Une nouvelle liste de tâches sera utilisée.")


def afficher_menu():
    print("\n===== GESTIONNAIRE DE TACHES =====")
    print("1. Ajouter une tâche")
    print("2. Afficher les tâches")
    print("3. Rechercher une tâche")
    print("4. Modifier une tâche")
    print("5. Supprimer une tâche")
    print("6. Marquer une tâche comme terminée")
    print("0. Quitter")


def ajouter_tache():
    print("\n--- Ajouter une tâche ---")

    titre = input("Titre : ").strip()

    if titre == "":
        print("Le titre ne peut pas être vide.")
        return

    description = input("Description : ").strip()
    priorite = input("Priorité (basse / moyenne / haute) : ").strip().lower()

    while priorite not in ["basse", "moyenne", "haute"]:
        print("Choix invalide.")
        priorite = input("Priorité : ").strip().lower()

    if len(taches) == 0:
        nouvel_id = 1
    else:
        nouvel_id = max(t["id"] for t in taches) + 1

    nouvelle_tache = {
        "id": nouvel_id,
        "titre": titre,
        "description": description,
        "priorite": priorite,
        "terminee": False
    }

    taches.append(nouvelle_tache)
    sauvegarder_taches()
    print("La tâche a été ajoutée avec succès.")


def afficher_taches():
    print("\n--- Liste des tâches ---")

    if len(taches) == 0:
        print("Aucune tâche pour le moment.")
        return

    for tache in taches:
        print("------------------------------")
        print("ID :", tache["id"])
        print("Titre :", tache["titre"])
        print("Description :", tache["description"])
        print("Priorité :", tache["priorite"])
        print("Statut :", "Terminée" if tache["terminee"] else "En cours")


def rechercher_tache():
    print("\n--- Rechercher une tâche ---")

    mot = input("Saisir le titre ou un mot à rechercher : ").strip().lower()

    if mot == "":
        print("La recherche ne peut pas être vide.")
        return

    resultats = []

    for tache in taches:
        if mot in tache["titre"].lower():
            resultats.append(tache)

    if len(resultats) == 0:
        print("Aucune tâche correspondante.")
    else:
        print("Résultat(s) trouvé(s) :")

        for tache in resultats:
            print("ID :", tache["id"],
                  "| Titre :", tache["titre"],
                  "| Priorité :", tache["priorite"])


def modifier_tache():
    print("\n--- Modifier une tâche ---")

    if len(taches) == 0:
        print("Il n'y a aucune tâche à modifier.")
        return

    try:
        identifiant = int(input("Saisir l'ID de la tâche : "))
    except ValueError:
        print("Erreur : l'ID doit être un nombre entier.")
        return

    for tache in taches:
        if tache["id"] == identifiant:

            nouveau_titre = input(
                "Nouveau titre (" + tache["titre"] + ") : "
            ).strip()

            nouvelle_description = input(
                "Nouvelle description : "
            ).strip()

            nouvelle_priorite = input(
                "Nouvelle priorité (" + tache["priorite"] + ") : "
            ).strip().lower()

            if nouveau_titre != "":
                tache["titre"] = nouveau_titre

            if nouvelle_description != "":
                tache["description"] = nouvelle_description

            if nouvelle_priorite != "":
                if nouvelle_priorite in ["basse", "moyenne", "haute"]:
                    tache["priorite"] = nouvelle_priorite
                else:
                    print("Priorité invalide : ancienne valeur conservée.")

            sauvegarder_taches()
            print("La tâche a été modifiée.")
            return

    print("Aucune tâche ne possède cet ID.")


def supprimer_tache():
    print("\n--- Supprimer une tâche ---")

    if len(taches) == 0:
        print("Aucune tâche à supprimer.")
        return

    try:
        identifiant = int(input("ID de la tâche à supprimer : "))
    except ValueError:
        print("Erreur : l'ID doit être un nombre entier.")
        return

    for tache in taches:
        if tache["id"] == identifiant:
            taches.remove(tache)
            sauvegarder_taches()
            print("La tâche a été supprimée avec succès.")
            return

    print("Aucune tâche ne possède cet ID.")


def terminer_tache():
    print("\n--- Marquer une tâche comme terminée ---")

    if len(taches) == 0:
        print("Aucune tâche disponible.")
        return

    try:
        identifiant = int(input("ID de la tâche : "))
    except ValueError:
        print("Erreur : l'ID doit être un nombre entier.")
        return

    for tache in taches:
        if tache["id"] == identifiant:

            if tache["terminee"]:
                print("Cette tâche est déjà terminée.")
            else:
                tache["terminee"] = True
                sauvegarder_taches()
                print("La tâche est maintenant terminée.")

            return

    print("Aucune tâche ne possède cet ID.")


def main():
    charger_taches()

    while True:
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
            supprimer_tache()

        elif choix == "6":
            terminer_tache()

        elif choix == "0":
            print("Fin du programme. Au revoir !")
            break

        else:
            print("Choix invalide. Veuillez choisir une option du menu.")


if __name__ == "__main__":
    main()
