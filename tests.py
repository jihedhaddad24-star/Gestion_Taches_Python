import contextlib
import io
import json
import os
import tempfile
import unittest
from unittest.mock import patch

import main


class TestGestionTaches(unittest.TestCase):

    def setUp(self):
        main.taches = []

    def exemple_tache(self):
        return {
            "id": 1,
            "titre": "Python",
            "description": "Réviser le cours",
            "priorite": "haute",
            "terminee": False
        }

    @patch("main.sauvegarder_taches")
    @patch("builtins.input", side_effect=[
        "Réviser Python", "Préparer le TP", "haute"
    ])
    def test_ajouter_tache(self, mock_input, mock_save):
        main.ajouter_tache()
        self.assertEqual(len(main.taches), 1)
        self.assertEqual(main.taches[0]["titre"], "Réviser Python")
        mock_save.assert_called_once()

    @patch("main.sauvegarder_taches")
    @patch("builtins.input", return_value="1")
    def test_supprimer_tache(self, mock_input, mock_save):
        main.taches.append(self.exemple_tache())
        main.supprimer_tache()
        self.assertEqual(main.taches, [])
        mock_save.assert_called_once()

    @patch("main.sauvegarder_taches")
    @patch("builtins.input", return_value="1")
    def test_terminer_tache(self, mock_input, mock_save):
        main.taches.append(self.exemple_tache())
        main.terminer_tache()
        self.assertTrue(main.taches[0]["terminee"])
        mock_save.assert_called_once()

    @patch("main.sauvegarder_taches")
    @patch("builtins.input", side_effect=["1", "Nouveau titre", "", "moyenne"])
    def test_modifier_tache(self, mock_input, mock_save):
        main.taches.append(self.exemple_tache())
        main.modifier_tache()
        self.assertEqual(main.taches[0]["titre"], "Nouveau titre")
        self.assertEqual(main.taches[0]["priorite"], "moyenne")
        mock_save.assert_called_once()

    @patch("builtins.input", return_value="py")
    def test_rechercher_tache(self, mock_input):
        main.taches.append(self.exemple_tache())
        sortie = io.StringIO()
        with contextlib.redirect_stdout(sortie):
            main.rechercher_tache()
        self.assertIn("Python", sortie.getvalue())

    def test_afficher_taches(self):
        main.taches.append(self.exemple_tache())
        sortie = io.StringIO()
        with contextlib.redirect_stdout(sortie):
            main.afficher_taches()
        self.assertIn("Python", sortie.getvalue())

    def test_afficher_liste_vide(self):
        sortie = io.StringIO()
        with contextlib.redirect_stdout(sortie):
            main.afficher_taches()
        self.assertIn("Aucune tâche", sortie.getvalue())

    def test_sauvegarder_et_charger(self):
        with tempfile.TemporaryDirectory() as dossier:
            chemin = os.path.join(dossier, "taches.json")
            ancienne_valeur = main.FICHIER
            try:
                main.FICHIER = chemin
                main.taches = [self.exemple_tache()]
                with contextlib.redirect_stdout(io.StringIO()):
                    main.sauvegarder_taches()
                main.taches = []
                with contextlib.redirect_stdout(io.StringIO()):
                    main.charger_taches()
                self.assertEqual(len(main.taches), 1)
                self.assertEqual(main.taches[0]["titre"], "Python")
            finally:
                main.FICHIER = ancienne_valeur

    def test_charger_fichier_json_invalide(self):
        with tempfile.TemporaryDirectory() as dossier:
            chemin = os.path.join(dossier, "taches.json")
            ancienne_valeur = main.FICHIER
            try:
                main.FICHIER = chemin
                with open(chemin, "w", encoding="utf-8") as fichier:
                    fichier.write("{ fichier invalide")
                main.taches = [self.exemple_tache()]
                with contextlib.redirect_stdout(io.StringIO()):
                    main.charger_taches()
                self.assertEqual(main.taches, [])
            finally:
                main.FICHIER = ancienne_valeur


if __name__ == "__main__":
    unittest.main()
