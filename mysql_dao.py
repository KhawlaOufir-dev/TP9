"""DAO MySQL : interface identique à SQLiteDAO.

Installer le connecteur avec : pip install mysql-connector-python
La configuration est lue depuis les variables d'environnement MYSQL_HOST,
MYSQL_PORT, MYSQL_USER, MYSQL_PASSWORD et MYSQL_DATABASE.
"""

import os

from models import Client, Produit


class MySQLDAO:
    def __init__(self, config=None):
        try:
            import mysql.connector
        except ImportError as exc:
            raise RuntimeError(
                "Connecteur MySQL absent. Installez-le avec "
                "'pip install mysql-connector-python'."
            ) from exc

        self._mysql = mysql.connector
        self.config = config or {
            "host": os.getenv("MYSQL_HOST", "localhost"),
            "port": int(os.getenv("MYSQL_PORT", "3306")),
            "user": os.getenv("MYSQL_USER", "root"),
            "password": os.getenv("MYSQL_PASSWORD", ""),
            "database": os.getenv("MYSQL_DATABASE", "boutique"),
        }
        self.creer_tables()

    def _connexion(self):
        return self._mysql.connect(**self.config)

    def creer_tables(self):
        conn = None
        try:
            conn = self._connexion()
            cursor = conn.cursor()
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS produits (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    nom VARCHAR(255) NOT NULL,
                    prix DECIMAL(10, 2) NOT NULL,
                    CONSTRAINT chk_prix CHECK (prix >= 0)
                )
            """)
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS clients (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    nom VARCHAR(255) NOT NULL,
                    email VARCHAR(255) NOT NULL UNIQUE
                )
            """)
            conn.commit()
        except self._mysql.Error as exc:
            if conn:
                conn.rollback()
            raise RuntimeError(f"Erreur MySQL lors de la création des tables : {exc}") from exc
        finally:
            if conn and conn.is_connected():
                conn.close()

    def _executer_lecture(self, sql, params=(), modele=None):
        conn = None
        try:
            conn = self._connexion()
            cursor = conn.cursor()
            cursor.execute(sql, params)
            rows = cursor.fetchall()
            if modele is None:
                return rows
            return [modele(*row) for row in rows]
        except self._mysql.Error as exc:
            raise RuntimeError(f"Erreur de lecture MySQL : {exc}") from exc
        finally:
            if conn and conn.is_connected():
                conn.close()

    def ajouter_produit(self, produit):
        if not produit.nom.strip():
            raise ValueError("Le nom du produit est obligatoire.")
        if produit.prix < 0:
            raise ValueError("Le prix ne peut pas être négatif.")
        return self._ajouter(
            "INSERT INTO produits (nom, prix) VALUES (%s, %s)",
            (produit.nom, produit.prix),
        )

    def ajouter_client(self, client):
        if not client.nom.strip() or not client.email.strip():
            raise ValueError("Le nom et l'email du client sont obligatoires.")
        return self._ajouter(
            "INSERT INTO clients (nom, email) VALUES (%s, %s)",
            (client.nom, client.email),
        )

    def _ajouter(self, sql, params):
        conn = None
        try:
            conn = self._connexion()
            cursor = conn.cursor()
            cursor.execute(sql, params)
            conn.commit()
            return cursor.lastrowid
        except self._mysql.Error as exc:
            if conn:
                conn.rollback()
            raise RuntimeError(f"Impossible d'ajouter l'enregistrement : {exc}") from exc
        finally:
            if conn and conn.is_connected():
                conn.close()

    def lister_produits(self):
        return self._executer_lecture(
            "SELECT id, nom, prix FROM produits ORDER BY id", modele=Produit
        )

    def lister_clients(self):
        return self._executer_lecture(
            "SELECT id, nom, email FROM clients ORDER BY id", modele=Client
        )

    def rechercher_client_par_email(self, email):
        rows = self._executer_lecture(
            "SELECT id, nom, email FROM clients WHERE email = %s", (email,)
        )
        return Client(*rows[0]) if rows else None

    def modifier_prix_produit(self, produit_id, nouveau_prix):
        if float(nouveau_prix) < 0:
            raise ValueError("Le prix ne peut pas être négatif.")
        conn = None
        try:
            conn = self._connexion()
            cursor = conn.cursor()
            cursor.execute(
                "UPDATE produits SET prix = %s WHERE id = %s",
                (float(nouveau_prix), produit_id),
            )
            conn.commit()
            return cursor.rowcount > 0
        except self._mysql.Error as exc:
            if conn:
                conn.rollback()
            raise RuntimeError(f"Modification du prix impossible : {exc}") from exc
        finally:
            if conn and conn.is_connected():
                conn.close()
