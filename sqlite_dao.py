"""DAO SQLite : mêmes méthodes publiques que MySQLDAO."""

import sqlite3

from models import Client, Produit


class SQLiteDAO:
    def __init__(self, db_path="boutique.db"):
        self.db_path = db_path
        self.creer_tables()

    def _connexion(self):
        connection = sqlite3.connect(self.db_path)
        connection.row_factory = sqlite3.Row
        return connection

    def creer_tables(self):
        try:
            with self._connexion() as conn:
                conn.execute("""
                    CREATE TABLE IF NOT EXISTS produits (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        nom TEXT NOT NULL,
                        prix REAL NOT NULL CHECK (prix >= 0)
                    )
                """)
                conn.execute("""
                    CREATE TABLE IF NOT EXISTS clients (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        nom TEXT NOT NULL,
                        email TEXT NOT NULL UNIQUE
                    )
                """)
        except sqlite3.Error as exc:
            raise RuntimeError(f"Erreur SQLite lors de la création des tables : {exc}") from exc

    def ajouter_produit(self, produit):
        if not produit.nom.strip():
            raise ValueError("Le nom du produit est obligatoire.")
        if produit.prix < 0:
            raise ValueError("Le prix ne peut pas être négatif.")
        try:
            with self._connexion() as conn:
                cursor = conn.execute(
                    "INSERT INTO produits (nom, prix) VALUES (?, ?)",
                    (produit.nom, produit.prix),
                )
                return cursor.lastrowid
        except sqlite3.Error as exc:
            raise RuntimeError(f"Impossible d'ajouter le produit : {exc}") from exc

    def ajouter_client(self, client):
        if not client.nom.strip() or not client.email.strip():
            raise ValueError("Le nom et l'email du client sont obligatoires.")
        try:
            with self._connexion() as conn:
                cursor = conn.execute(
                    "INSERT INTO clients (nom, email) VALUES (?, ?)",
                    (client.nom, client.email),
                )
                return cursor.lastrowid
        except sqlite3.Error as exc:
            raise RuntimeError(f"Impossible d'ajouter le client : {exc}") from exc

    def lister_produits(self):
        try:
            with self._connexion() as conn:
                rows = conn.execute("SELECT id, nom, prix FROM produits ORDER BY id").fetchall()
                return [Produit(row["id"], row["nom"], row["prix"]) for row in rows]
        except sqlite3.Error as exc:
            raise RuntimeError(f"Impossible de lister les produits : {exc}") from exc

    def lister_clients(self):
        try:
            with self._connexion() as conn:
                rows = conn.execute("SELECT id, nom, email FROM clients ORDER BY id").fetchall()
                return [Client(row["id"], row["nom"], row["email"]) for row in rows]
        except sqlite3.Error as exc:
            raise RuntimeError(f"Impossible de lister les clients : {exc}") from exc

    def rechercher_client_par_email(self, email):
        try:
            with self._connexion() as conn:
                row = conn.execute(
                    "SELECT id, nom, email FROM clients WHERE email = ?", (email,)
                ).fetchone()
                return Client(row["id"], row["nom"], row["email"]) if row else None
        except sqlite3.Error as exc:
            raise RuntimeError(f"Recherche du client impossible : {exc}") from exc

    def modifier_prix_produit(self, produit_id, nouveau_prix):
        if float(nouveau_prix) < 0:
            raise ValueError("Le prix ne peut pas être négatif.")
        try:
            with self._connexion() as conn:
                cursor = conn.execute(
                    "UPDATE produits SET prix = ? WHERE id = ?",
                    (float(nouveau_prix), produit_id),
                )
                return cursor.rowcount > 0
        except sqlite3.Error as exc:
            raise RuntimeError(f"Modification du prix impossible : {exc}") from exc
