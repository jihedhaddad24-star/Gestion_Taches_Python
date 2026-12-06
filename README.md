# Gestionnaire de tâches - Partie 2

## 1. Présentation
Cette application Python permet de gérer une liste de tâches quotidiennes à travers un menu interactif dans le terminal.

## 2. Fonctionnalités
- Ajouter une tâche.
- Afficher toutes les tâches.
- Rechercher une tâche par son titre.
- Modifier une tâche.
- Supprimer une tâche.
- Marquer une tâche comme terminée.
- Sauvegarder les tâches dans un fichier JSON.
- Recharger automatiquement les tâches au démarrage.
- Gérer certaines erreurs de saisie et les problèmes de fichier.

## 3. Structure du projet
- `main.py` : programme principal.
- `tests.py` : tests unitaires.
- `taches.json` : fichier de sauvegarde créé automatiquement.
- `.gitignore` : fichiers ignorés par Git.

## 4. Installation
1. Installer Python.
2. Télécharger ou cloner le projet.
3. Ouvrir le dossier dans Visual Studio Code.
4. Ouvrir le terminal intégré.

Aucune bibliothèque externe n'est nécessaire.

## 5. Exécution
Dans le terminal, exécuter :
```bash
python main.py
```

## 6. Exécution des tests
Exécuter :
```bash
python -m unittest tests.py
```

## 7. Exemple d'utilisation
1. Choisir `1` pour ajouter une tâche.
2. Saisir le titre, la description et la priorité.
3. Choisir `2` pour afficher les tâches.
4. Choisir `3` pour rechercher une tâche.
5. Choisir `4` pour modifier une tâche.
6. Choisir `5` pour supprimer une tâche.
7. Choisir `6` pour marquer une tâche comme terminée.
8. Choisir `0` pour quitter.

Les tâches sont enregistrées automatiquement dans `taches.json`.

## 8. Technologies utilisées
- Python
- JSON
- Git et GitHub
- Visual Studio Code

## 9. Auteur
Jihed Haddad

GLSI - ECUEF121
