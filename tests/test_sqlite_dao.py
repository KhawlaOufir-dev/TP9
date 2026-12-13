import tempfile
import unittest
from pathlib import Path

from models import Client, Produit
from sqlite_dao import SQLiteDAO


class TestSQLiteDAO(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.dao = SQLiteDAO(str(Path(self.temp_dir.name) / "test_boutique.db"))

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_ajouter_et_lister_produit(self):
        produit_id = self.dao.ajouter_produit(Produit(nom="Clavier", prix=249.9))
        produits = self.dao.lister_produits()
        self.assertGreater(produit_id, 0)
        self.assertEqual(len(produits), 1)
        self.assertEqual(produits[0].nom, "Clavier")
        self.assertAlmostEqual(produits[0].prix, 249.9)

    def test_ajouter_et_rechercher_client(self):
        client_id = self.dao.ajouter_client(Client(nom="Sara", email="sara@example.com"))
        client = self.dao.rechercher_client_par_email("sara@example.com")
        self.assertGreater(client_id, 0)
        self.assertIsNotNone(client)
        self.assertEqual(client.nom, "Sara")

    def test_client_introuvable(self):
        self.assertIsNone(self.dao.rechercher_client_par_email("absent@example.com"))

    def test_modifier_prix(self):
        produit_id = self.dao.ajouter_produit(Produit(nom="Souris", prix=100))
        self.assertTrue(self.dao.modifier_prix_produit(produit_id, 125))
        self.assertAlmostEqual(self.dao.lister_produits()[0].prix, 125)

    def test_prix_negatif_refuse(self):
        with self.assertRaises(ValueError):
            self.dao.ajouter_produit(Produit(nom="Erreur", prix=-1))
        with self.assertRaises(ValueError):
            self.dao.modifier_prix_produit(1, -5)


if __name__ == "__main__":
    unittest.main()
