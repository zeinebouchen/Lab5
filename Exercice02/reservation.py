
import logging


# 1. Configuration du logger
logging.basicConfig(
    filename="reservations.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


# 2. Exception mere
class ReservationException(Exception):
    def __init__(self, message):
        super().__init__(message)


# 3. Exceptions personnalisees
class CapaciteDepasseeException(ReservationException):
    pass


class NombreInvalideException(ReservationException):
    pass


class NomClientInvalideException(ReservationException):
    pass


# 4. Classe Evenement
class Evenement:
    def __init__(self, nom, capacite):
        self.nom = nom
        self.capacite = capacite
        self.places_reservees = 0

    def reserver(self, nom_client, nb_places):
        try:
            if not nom_client.strip():
                raise NomClientInvalideException(
                    "Nom du client requis."
                )

            if nb_places <= 0:
                raise NombreInvalideException(
                    "Nombre de places invalide."
                )

            if self.places_reservees + nb_places > self.capacite:
                raise CapaciteDepasseeException(
                    "Capacite depassee."
                )

            self.places_reservees += nb_places

            print(
                f"Reservation confirmee pour {nom_client} "
                f"({nb_places} places)."
            )

            logging.info(
                f"Reservation reussie pour {nom_client}"
            )

        except ReservationException as e:
            logging.error(f"Echec de reservation : {e}")
            raise

    def afficher(self):
        print(
            f"Evenement: {self.nom} — "
            f"{self.places_reservees}/{self.capacite} "
            f"places reservees"
        )


# 5. Exemple d'utilisation
if __name__ == "__main__":

    event = Evenement("Concert", 5)

    try:
        event.reserver("", 2)
        event.afficher()

    except ReservationException as e:
        print("Erreur:", e)
