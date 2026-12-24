# Exercice 02 — Récupérer et parcourir une collection de données JSON

## 1. Présentation

Dans l'exercice précédent, nous avons récupéré les informations d'un seul utilisateur.

Dans cet exercice, nous allons récupérer plusieurs utilisateurs en une seule requête, puis parcourir les données pour afficher leurs informations.

Nous allons notamment apprendre à manipuler une liste de dictionnaires Python.

**Niveau :** Débutant

**Module :** API Fundamentals

**Fichier Python associé :** `exercise_02.py`

## 2. Objectifs pédagogiques

À la fin de cet exercice, l'apprenant doit être capable de :

- Récupérer une collection de données depuis une API.
- Comprendre la différence entre un dictionnaire et une liste.
- Convertir une réponse JSON en liste Python.
- Utiliser la fonction `len()`.
- Parcourir une liste avec une boucle `for`.
- Accéder aux dictionnaires imbriqués.
- Exploiter plusieurs informations retournées par une API.

## 3. Prérequis

L'apprenant doit :

- Avoir réalisé l'exercice 01.
- Avoir Python installé.
- Avoir installé la bibliothèque `requests`.
- Connaître les variables, les listes et les dictionnaires.
- Comprendre le fonctionnement d'une requête GET.

## 4. Environnement technique

| Outil | Utilisation |
|---|---|
| Python | Langage de programmation |
| Requests | Communication HTTP |
| JSONPlaceholder | API de démonstration |
| VS Code | Éditeur recommandé |

Aucune nouvelle bibliothèque n'est nécessaire.

## 5. Notions théoriques

### 5.1. Qu'est-ce qu'une collection de données ?

Une collection est un ensemble de plusieurs éléments regroupés dans une même structure.

Par exemple, une API peut retourner plusieurs utilisateurs :

```json
[
    {
        "id": 1,
        "name": "Leanne Graham"
    },
    {
        "id": 2,
        "name": "Ervin Howell"
    }
]
```

Ce format correspond à un tableau JSON.

Après conversion avec `response.json()`, Python obtient une liste contenant des dictionnaires.

### 5.2. Comprendre une liste de dictionnaires

Exemple en Python :

```python
users = [
    {"id": 1, "name": "Leanne Graham"},
    {"id": 2, "name": "Ervin Howell"}
]
```

Accéder au premier utilisateur :

```python
users[0]
```

Accéder à son nom :

```python
users[0]["name"]
```

Attention : les indices d'une liste commencent à zéro.

### 5.3. Utiliser len()

La fonction `len()` permet de connaître le nombre d'éléments d'une liste.

```python
print(len(users))
```

Résultat :

```text
2
```

### 5.4. Parcourir une liste avec for

Une boucle `for` permet de traiter chaque élément d'une collection.

```python
for user in users:
    print(user["name"])
```

La variable `user` représente successivement chaque dictionnaire de la liste.

### 5.5. Accéder aux données imbriquées

Les données d'un utilisateur contiennent également des dictionnaires.

Exemple :

```python
user = {
    "name": "Leanne Graham",
    "company": {
        "name": "Romaguera-Crona"
    },
    "address": {
        "city": "Gwenborough"
    }
}
```

Pour accéder au nom de l'entreprise :

```python
user["company"]["name"]
```

Pour accéder à la ville :

```python
user["address"]["city"]
```

## 6. Travail demandé

Récupérer tous les utilisateurs disponibles sur l'API JSONPlaceholder.

### URL de l'API

```text
https://jsonplaceholder.typicode.com/users
```

### Consignes

1. Importer la bibliothèque `requests`.
2. Déclarer l'URL.
3. Envoyer une requête GET avec un délai d'attente de 10 secondes.
4. Afficher le code de statut HTTP.
5. Vérifier les erreurs HTTP.
6. Convertir la réponse JSON en objet Python.
7. Afficher le nombre total d'utilisateurs.
8. Parcourir tous les utilisateurs.
9. Afficher pour chaque utilisateur :
   - Son nom.
   - Son adresse e-mail.
   - Son numéro de téléphone.
   - Le nom de son entreprise.
   - Sa ville.

## 7. Code de départ

Dans `exercise_02.py` :

```python
import requests

url = "https://jsonplaceholder.typicode.com/users"

# Envoyer la requête GET

# Afficher le statut HTTP

# Vérifier les erreurs HTTP

# Convertir la réponse JSON

# Afficher le nombre total d'utilisateurs

# Parcourir les utilisateurs

# Afficher leurs informations
```

## 8. Indications

### Effectuer la requête

```python
response = requests.get(url, timeout=10)
```

### Vérifier les erreurs HTTP

```python
response.raise_for_status()
```

### Convertir la réponse

```python
users = response.json()
```

### Compter les utilisateurs

```python
len(users)
```

### Parcourir les utilisateurs

```python
for user in users:
    print(user["name"])
```

### Accéder aux données imbriquées

```python
user["company"]["name"]
user["address"]["city"]
```

## 9. Résultat attendu

L'API JSONPlaceholder retourne normalement 10 utilisateurs.

Le programme doit donc afficher :

```text
Code HTTP : 200
Nombre total d'utilisateurs : 10

Informations utilisateur
Nom : ...
Email : ...
Téléphone : ...
Entreprise : ...
Ville : ...
```

Les valeurs exactes doivent provenir de la réponse du serveur.

## 10. Exécution

Depuis la racine du dépôt :

```bash
python 01-api-fundamentals/exercises/exercise_02.py
```

## 11. Erreurs fréquentes

| Erreur | Explication | Solution |
|---|---|---|
| `TypeError` | Mauvaise manipulation de la structure | Vérifier si la donnée est une liste ou un dictionnaire |
| `KeyError` | Clé inexistante | Vérifier le nom de la clé |
| `IndexError` | Indice de liste inexistant | Vérifier les limites de la liste |
| `Timeout` | Délai de réponse dépassé | Vérifier la connexion |
| `HTTPError` | Erreur HTTP | Vérifier le statut et l'URL |

## 12. Critères de validation

- La requête GET fonctionne.
- Les erreurs HTTP sont vérifiées.
- La réponse est convertie en liste Python.
- Le nombre total d'utilisateurs est affiché.
- Tous les utilisateurs sont parcourus.
- Les cinq informations demandées sont correctement affichées.
- Le programme s'exécute sans erreur.

## 13. Pour aller plus loin

Documentation :

- Python — Les listes : https://docs.python.org/3/tutorial/introduction.html#lists
- Python — Les dictionnaires : https://docs.python.org/3/tutorial/datastructures.html#dictionaries
- Requests : https://requests.readthedocs.io/en/latest/
- JSONPlaceholder : https://jsonplaceholder.typicode.com/

**Compétence acquise :** récupérer, parcourir et exploiter une collection de données provenant d'une API REST.