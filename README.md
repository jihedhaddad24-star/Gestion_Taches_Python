# Gestionnaire de tâches – Projet Python

## 1. Présentation du projet

Ce projet consiste à développer une application Python permettant de gérer les tâches quotidiennes de manière simple et organisée.

L'application fonctionne avec un menu interactif dans le terminal.

## 2. Objectifs

- Ajouter une tâche.
- Afficher toutes les tâches.
- Rechercher une tâche.
- Modifier une tâche.
- Supprimer une tâche.
- Marquer une tâche comme terminée.
- Sauvegarder et recharger les tâches automatiquement.

## 3. Technologies utilisées

- Langage : Python
- Éditeur : Visual Studio Code
- Format de stockage : JSON
- Bibliothèques : json, os et unittest

## 4. Structure du projet

```text
Gestion_Taches_Python/
│
├── main.py
├── tests.py
├── taches.json
└── README.md
```

## 5. Installation

1. Installer Python.
2. Ouvrir le dossier du projet avec Visual Studio Code.
3. Ouvrir le terminal.
4. Exécuter la commande suivante :

```bash
python main.py
```

## 6. Utilisation

Au démarrage, un menu propose les options suivantes :

1. Ajouter une tâche.
2. Afficher les tâches.
3. Rechercher une tâche.
4. Modifier une tâche.
5. Supprimer une tâche.
6. Marquer une tâche comme terminée.
0. Quitter le programme.

L'utilisateur choisit une option et suit les instructions affichées dans le terminal.

## 7. Sauvegarde des données

Les tâches sont enregistrées automatiquement dans le fichier `taches.json`.

Au démarrage du programme, les données sont automatiquement rechargées depuis ce fichier.

Cela permet de conserver les tâches même après la fermeture du programme.

## 8. Gestion des erreurs

Le programme utilise des contrôles pour éviter les erreurs :

- Vérification des champs obligatoires.
- Vérification des priorités.
- Vérification des identifiants.
- Gestion des saisies non numériques.
- Gestion des fichiers absents ou corrompus.

## 9. Tests

Le fichier `tests.py` contient plusieurs tests permettant de vérifier les fonctionnalités principales.

Pour lancer les tests :

```bash
python -m unittest tests -v
```

## 10. Conclusion

Ce projet permet de mettre en pratique les notions fondamentales de Python, notamment les fonctions, les listes, les dictionnaires, les conditions, les boucles, la gestion des erreurs et la manipulation des fichiers JSON.