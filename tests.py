
import unittest
from unittest.mock import patch
from contextlib import redirect_stdout
from io import StringIO
import tempfile
import os
import json
import main


class TestGestionTaches(unittest.TestCase):

    def setUp(self):
        main.taches.clear()

    def ajouter_tache_test(self):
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
        main.taches.append(self.ajouter_tache_test())

        main.supprimer_tache()

        self.assertEqual(len(main.taches), 0)
        mock_save.assert_called_once()

    @patch("main.sauvegarder_taches")
    @patch("builtins.input", return_value="1")
    def test_terminer_tache(self, mock_input, mock_save):
        main.taches.append(self.ajouter_tache_test())

        main.terminer_tache()

        self.assertTrue(main.taches[0]["terminee"])
        mock_save.assert_called_once()

    def test_afficher_taches(self):
        main.taches.append(self.ajouter_tache_test())

        sortie = StringIO()

        with redirect_stdout(sortie):
            main.afficher_taches()

        self.assertIn("Python", sortie.getvalue())
        self.assertIn("Réviser le cours", sortie.getvalue())

    def test_liste_vide(self):
        sortie = StringIO()

        with redirect_stdout(sortie):
            main.afficher_taches()

        self.assertIn("Aucune tâche", sortie.getvalue())

    @patch("main.sauvegarder_taches")
    @patch("builtins.input", side_effect=[
        "1", "Nouveau titre", "Nouvelle description", "moyenne"
    ])
    def test_modifier_tache(self, mock_input, mock_save):
        main.taches.append(self.ajouter_tache_test())

        main.modifier_tache()

        self.assertEqual(main.taches[0]["titre"], "Nouveau titre")
        self.assertEqual(
            main.taches[0]["description"], "Nouvelle description"
        )
        self.assertEqual(main.taches[0]["priorite"], "moyenne")
        mock_save.assert_called_once()

    def test_rechercher_tache(self):
        main.taches.append(self.ajouter_tache_test())

        sortie = StringIO()

        with patch("builtins.input", return_value="python"):
            with redirect_stdout(sortie):
                main.rechercher_tache()

        self.assertIn("Python", sortie.getvalue())

    def test_sauvegarder_et_charger(self):
        with tempfile.TemporaryDirectory() as dossier:
            ancien_fichier = main.FICHIER
            main.FICHIER = os.path.join(dossier, "taches.json")

            try:
                main.taches.append(self.ajouter_tache_test())
                main.sauvegarder_taches()

                main.taches.clear()
                main.charger_taches()

                self.assertEqual(len(main.taches), 1)
                self.assertEqual(main.taches[0]["titre"], "Python")
            finally:
                main.FICHIER = ancien_fichier

    def test_fichier_json_corrompu(self):
        with tempfile.TemporaryDirectory() as dossier:
            ancien_fichier = main.FICHIER
            main.FICHIER = os.path.join(dossier, "taches.json")

            try:
                with open(main.FICHIER, "w", encoding="utf-8") as fichier:
                    fichier.write("{ fichier invalide")

                sortie = StringIO()

                with redirect_stdout(sortie):
                    main.charger_taches()

                self.assertEqual(len(main.taches), 0)
                self.assertIn("Erreur", sortie.getvalue())
            finally:
                main.FICHIER = ancien_fichier


if __name__ == "__main__":
    unittest.main()
