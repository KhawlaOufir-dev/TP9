# Mini-projet Python — Gestion d'une boutique

Application en programmation orientée objet permettant de gérer des produits et des clients avec deux moteurs de base de données : **SQLite** et **MySQL**.

## Structure

- `models.py` : classes métier `Produit` et `Client`.
- `sqlite_dao.py` : accès aux données SQLite.
- `mysql_dao.py` : accès aux données MySQL avec la même interface.
- `main.py` : menu interactif en ligne de commande.
- `tests/test_sqlite_dao.py` : tests automatisés du DAO SQLite.
- `boutique.db` : base SQLite créée automatiquement au premier lancement.

## Fonctionnalités

- Ajouter et lister les produits.
- Ajouter et lister les clients.
- Rechercher un client par son email.
- Modifier le prix d'un produit.
- Choisir SQLite ou MySQL au démarrage.

## Prérequis

Python 3.10 ou supérieur.

SQLite est inclus avec Python. Pour MySQL, installer le connecteur :

```bash
python -m pip install -r requirements.txt
```

## Lancer avec SQLite

```bash
python main.py
```

Choisir l'option **1**. La base `boutique.db` et ses tables sont créées automatiquement.

## Préparer MySQL

Créer la base une seule fois dans MySQL :

```sql
CREATE DATABASE boutique CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

Configurer les variables d'environnement avant de lancer le programme.

Linux/macOS :

```bash
export MYSQL_HOST=localhost
export MYSQL_PORT=3306
export MYSQL_USER=root
export MYSQL_PASSWORD='votre_mot_de_passe'
export MYSQL_DATABASE=boutique
python main.py
```

Windows PowerShell :

```powershell
$env:MYSQL_HOST="localhost"
$env:MYSQL_PORT="3306"
$env:MYSQL_USER="root"
$env:MYSQL_PASSWORD="votre_mot_de_passe"
$env:MYSQL_DATABASE="boutique"
python main.py
```

Choisir l'option **2**. Les tables sont créées automatiquement. Ne mettez pas le mot de passe dans le code source ni dans Git.

## Tests automatisés

Depuis la racine du projet :

```bash
python -m unittest discover -s tests -v
```

Les tests utilisent une base SQLite temporaire : ils ne modifient pas votre base personnelle `boutique.db`.

## Interface commune des DAO

Les deux classes exposent les mêmes méthodes :

- `ajouter_produit(produit)` — retourne l'identifiant créé.
- `ajouter_client(client)` — retourne l'identifiant créé.
- `lister_produits()` — retourne une liste de `Produit`.
- `lister_clients()` — retourne une liste de `Client`.
- `rechercher_client_par_email(email)` — retourne un `Client` ou `None`.
- `modifier_prix_produit(id, nouveau_prix)` — retourne `True` si une ligne a été modifiée.

Les requêtes utilisent des paramètres SQL, et les erreurs de connexion ou d'exécution sont signalées clairement.


## Évaluation du projet

### Détail du barème

| Critère | Note | Éléments évalués |
|---|---:|---|
| Respect des consignes | **5 / 7** | Les classes `Produit` et `Client` sont implémentées ; les opérations CRUD sont disponibles pour SQLite et MySQL ; un menu CLI permet de tester les opérations. |
| Qualité du code | **4 / 5** | Le code est organisé et suit les bonnes pratiques ; les noms des variables et des fonctions sont clairs et significatifs. |
| Fonctionnement et tests | **3 / 5** | Des tests automatisés sont présents pour vérifier le fonctionnement des opérations CRUD. |
| Documentation | **2 / 3** | Le README présente le projet et explique son utilisation. |
| **Total** | **14 / 20** | |

### Évaluation par étape

- **Respect des consignes — 5 / 7 :** implémentation des classes métier, des opérations CRUD pour les deux bases de données et du menu en ligne de commande.
- **Qualité du code — 4 / 5 :** organisation du projet, bonnes pratiques et noms explicites.
- **Fonctionnement et tests — 3 / 5 :** présence de tests automatisés couvrant les opérations du DAO.
- **Documentation — 2 / 3 :** présence d'un README décrivant le projet et les étapes d'utilisation.
