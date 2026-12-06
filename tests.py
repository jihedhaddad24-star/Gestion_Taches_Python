
import unittest
from unittest.mock import patch
import main


class TestGestionTaches(unittest.TestCase):

    def setUp(self):
        main.taches.clear()

    @patch("main.sauvegarder_taches")
    @patch("builtins.input", side_effect=[
        "Réviser Python",
        "Préparer le TP",
        "haute"
    ])
    def test_ajouter_tache(self, mock_input, mock_save):
        main.ajouter_tache()

        self.assertEqual(len(main.taches), 1)
        self.assertEqual(main.taches[0]["titre"], "Réviser Python")

    @patch("main.sauvegarder_taches")
    @patch("builtins.input", return_value="1")
    def test_supprimer_tache(self, mock_input, mock_save):
        main.taches.append({
            "id": 1,
            "titre": "Python",
            "description": "Test",
            "priorite": "haute",
            "terminee": False
        })

        main.supprimer_tache()

        self.assertEqual(len(main.taches), 0)

    @patch("main.sauvegarder_taches")
    @patch("builtins.input", return_value="1")
    def test_terminer_tache(self, mock_input, mock_save):
        main.taches.append({
            "id": 1,
            "titre": "Python",
            "description": "Test",
            "priorite": "haute",
            "terminee": False
        })

        main.terminer_tache()

        self.assertTrue(main.taches[0]["terminee"])

    def test_afficher_taches(self):
        main.taches.append({
            "id": 1,
            "titre": "Python",
            "description": "Test",
            "priorite": "haute",
            "terminee": False
        })

        self.assertEqual(len(main.taches), 1)

    def test_liste_vide(self):
        self.assertEqual(len(main.taches), 0)


if __name__ == "__main__":
    unittest.main()
