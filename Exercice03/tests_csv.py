
import unittest
import os
import tempfile

from csv_reader import (
    charger_csv,
    FichierIntrouvableException,
    LigneInvalideException,
    PrixNegatifException
)


class TestCsvReader(unittest.TestCase):

    def creer_fichier(self, contenu):
        fichier = tempfile.NamedTemporaryFile(
            mode="w",
            encoding="utf-8",
            delete=False
        )
        fichier.write(contenu)
        fichier.close()
        self.addCleanup(os.remove, fichier.name)
        return fichier.name

    # Test CSV valide
    def test_csv_valide(self):
        chemin = self.creer_fichier(
            "id;nom;prix\n"
            "1;Clavier;150\n"
            "2;Souris;80\n"
            "3;Ecran;1200\n"
        )

        articles = charger_csv(chemin)

        self.assertEqual(len(articles), 3)
        self.assertEqual(articles[0]["nom"], "Clavier")
        self.assertEqual(articles[0]["prix"], 150.0)

    # Test fichier absent
    def test_fichier_absent(self):
        with self.assertRaises(FichierIntrouvableException):
            charger_csv("fichier_inexistant.csv")

    # Test prix non numérique
    def test_prix_non_numerique(self):
        chemin = self.creer_fichier(
            "id;nom;prix\n"
            "1;Clavier;abc\n"
        )

        with self.assertRaises(LigneInvalideException):
            charger_csv(chemin)

    # Test prix négatif
    def test_prix_negatif(self):
        chemin = self.creer_fichier(
            "id;nom;prix\n"
            "1;Clavier;-100\n"
        )

        with self.assertRaises(PrixNegatifException):
            charger_csv(chemin)

    # Test nombre de colonnes incorrect
    def test_ligne_invalide(self):
        chemin = self.creer_fichier(
            "id;nom;prix\n"
            "1;Clavier\n"
        )

        with self.assertRaises(LigneInvalideException):
            charger_csv(chemin)


if __name__ == "__main__":
    unittest.main()
