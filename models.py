"""Classes métier du mini-projet Boutique."""


class Produit:
    def __init__(self, id=None, nom="", prix=0.0):
        self.id = id
        self.nom = nom
        self.prix = float(prix)

    def __str__(self):
        return f"Produit(id={self.id}, nom={self.nom!r}, prix={self.prix:.2f})"


class Client:
    def __init__(self, id=None, nom="", email=""):
        self.id = id
        self.nom = nom
        self.email = email

    def __str__(self):
        return f"Client(id={self.id}, nom={self.nom!r}, email={self.email!r})"
