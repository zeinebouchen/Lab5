
import os


# Exception de base
class CsvException(Exception):
    pass


# Exceptions personnalisées
class FichierIntrouvableException(CsvException):
    pass


class LigneInvalideException(CsvException):
    pass


class PrixNegatifException(CsvException):
    pass


def charger_csv(chemin):
    articles = []

    # Vérifier l'existence du fichier
    if not os.path.isfile(chemin):
        raise FichierIntrouvableException(
            f"Le fichier '{chemin}' est introuvable."
        )

    with open(chemin, "r", encoding="utf-8") as fichier:

        for numero, ligne in enumerate(fichier, start=1):

            # Ignorer les lignes vides
            if not ligne.strip():
                continue

            colonnes = ligne.strip().split(";")

            # Ignorer l'en-tête
            if numero == 1 and colonnes == ["id", "nom", "prix"]:
                continue

            # Vérifier le nombre de colonnes
            if len(colonnes) != 3:
                raise LigneInvalideException(
                    f"Ligne {numero} : trois colonnes sont attendues."
                )

            identifiant, nom, prix = colonnes

            # Vérifier les champs obligatoires
            if not identifiant.strip() or not nom.strip():
                raise LigneInvalideException(
                    f"Ligne {numero} : identifiant ou nom manquant."
                )

            # Vérifier que le prix est numérique
            try:
                prix = float(prix)
            except ValueError:
                raise LigneInvalideException(
                    f"Ligne {numero} : le prix doit être numérique."
                )

            # Vérifier que le prix est strictement positif
            if prix <= 0:
                raise PrixNegatifException(
                    f"Ligne {numero} : le prix doit être positif."
                )

            article = {
                "id": identifiant.strip(),
                "nom": nom.strip(),
                "prix": prix
            }

            articles.append(article)

    return articles
