"""Point d'entrée : choisir SQLite ou MySQL puis tester les opérations."""

from models import Client, Produit
from sqlite_dao import SQLiteDAO


def choisir_base():
    print("\n=== Gestion de la boutique ===")
    print("1. SQLite (boutique.db)")
    print("2. MySQL (base boutique)")
    choix = input("Votre choix : ").strip()
    if choix == "1":
        return SQLiteDAO()
    if choix == "2":
        from mysql_dao import MySQLDAO
        return MySQLDAO()
    raise ValueError("Choix de base invalide.")


def afficher_menu():
    print("""
--- MENU ---
1. Ajouter un produit
2. Lister les produits
3. Ajouter un client
4. Lister les clients
5. Rechercher un client par email
6. Modifier le prix d'un produit
0. Quitter
""")


def executer(dao):
    while True:
        afficher_menu()
        choix = input("Votre choix : ").strip()
        try:
            if choix == "1":
                nom = input("Nom du produit : ").strip()
                prix = float(input("Prix : "))
                if not nom or prix < 0:
                    raise ValueError("Nom obligatoire et prix positif ou nul.")
                produit_id = dao.ajouter_produit(Produit(nom=nom, prix=prix))
                print(f"Produit ajouté avec l'identifiant {produit_id}.")
            elif choix == "2":
                produits = dao.lister_produits()
                print("\n".join(map(str, produits)) if produits else "Aucun produit.")
            elif choix == "3":
                nom = input("Nom du client : ").strip()
                email = input("Email : ").strip()
                if not nom or not email:
                    raise ValueError("Le nom et l'email sont obligatoires.")
                client_id = dao.ajouter_client(Client(nom=nom, email=email))
                print(f"Client ajouté avec l'identifiant {client_id}.")
            elif choix == "4":
                clients = dao.lister_clients()
                print("\n".join(map(str, clients)) if clients else "Aucun client.")
            elif choix == "5":
                email = input("Email à rechercher : ").strip()
                client = dao.rechercher_client_par_email(email)
                print(client if client else "Aucun client trouvé.")
            elif choix == "6":
                produit_id = int(input("Identifiant du produit : "))
                prix = float(input("Nouveau prix : "))
                if dao.modifier_prix_produit(produit_id, prix):
                    print("Prix modifié.")
                else:
                    print("Aucun produit ne correspond à cet identifiant.")
            elif choix == "0":
                print("Au revoir !")
                break
            else:
                print("Choix invalide.")
        except (ValueError, RuntimeError) as exc:
            print(f"Erreur : {exc}")


if __name__ == "__main__":
    try:
        executer(choisir_base())
    except (ValueError, RuntimeError) as exc:
        print(f"Impossible de démarrer : {exc}")
