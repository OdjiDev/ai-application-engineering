# Exercice 01 — Effectuer sa première requête API avec Python

## 1. Présentation

Dans cet exercice, nous allons effectuer notre première communication avec un serveur distant à travers une API REST.

Une API (Application Programming Interface) permet à deux applications de communiquer et d'échanger des données.

Nous utiliserons Python et la bibliothèque `requests` pour envoyer une requête HTTP GET et récupérer les informations d'un utilisateur.

**Niveau :** Débutant

**Module :** API Fundamentals

**Fichier Python associé :** `exercise_01.py`

## 2. Objectifs pédagogiques

À la fin de cet exercice, l'apprenant doit être capable de :

- Comprendre le principe d'une requête HTTP.
- Utiliser une API REST publique.
- Envoyer une requête GET avec Python.
- Lire le code de statut HTTP.
- Récupérer une réponse au format JSON.
- Convertir une réponse JSON en objet Python.
- Accéder aux informations d'un dictionnaire.

## 3. Prérequis

Avant de commencer, il faut :

- Avoir Python installé.
- Connaître les variables Python.
- Connaître les dictionnaires Python.
- Savoir exécuter un fichier Python dans un terminal.
- Disposer d'une connexion Internet.

## 4. Environnement technique

Nous utiliserons :

| Outil | Utilisation |
|---|---|
| Python | Langage de programmation |
| Requests | Bibliothèque de communication HTTP |
| JSONPlaceholder | API publique de démonstration |
| VS Code | Éditeur de code recommandé |

Installation de la bibliothèque :

```bash
python -m pip install requests
```

Vérification :

```bash
python -m pip show requests
```

## 5. Notions théoriques

### 5.1. Qu'est-ce qu'une API REST ?

Une API REST est une interface permettant à une application cliente de communiquer avec un serveur à travers le protocole HTTP.

Dans notre exercice :

- Le client est notre programme Python.
- Le serveur est JSONPlaceholder.
- La requête est envoyée depuis Python.
- La réponse est retournée par le serveur.

### 5.2. Qu'est-ce qu'une requête GET ?

GET est une méthode HTTP utilisée pour demander des informations à un serveur.

Exemple :

```text
GET https://jsonplaceholder.typicode.com/users/3
```

Cette requête demande les informations de l'utilisateur dont l'identifiant est 3.

### 5.3. Qu'est-ce que JSON ?

JSON (JavaScript Object Notation) est un format textuel utilisé pour échanger des données.

Exemple :

```json
{
    "id": 3,
    "name": "Clementine Bauch",
    "email": "Samantha.Megane@gmail.com"
}
```

Python permet de convertir ce JSON en dictionnaire ou en liste selon sa structure.

### 5.4. Comprendre les propriétés de la réponse

Avec `requests`, nous pouvons utiliser plusieurs propriétés importantes :

| Instruction | Signification |
|---|---|
| `response.status_code` | Code de statut HTTP |
| `response.text` | Corps de la réponse sous forme de texte |
| `response.json()` | Conversion du JSON en objet Python |

Exemple :

```python
print(response.status_code)
user = response.json()
print(user["name"])
```

Le code HTTP `200` indique que la requête a réussi.

## 6. Travail demandé

Créer un programme Python capable de récupérer les informations d'un utilisateur depuis une API publique.

### URL à utiliser

```text
https://jsonplaceholder.typicode.com/users/3
```

### Consignes

1. Importer la bibliothèque `requests`.
2. Déclarer l'URL de l'API dans une variable.
3. Envoyer une requête GET.
4. Définir un délai d'attente de 10 secondes.
5. Afficher le code de statut HTTP.
6. Vérifier les erreurs HTTP.
7. Convertir la réponse JSON en objet Python.
8. Afficher les informations suivantes :
   - Nom de l'utilisateur.
   - Adresse e-mail.
   - Numéro de téléphone.
   - Nom de l'entreprise.
   - Ville.

## 7. Code de départ

Dans `exercise_01.py`, commencer avec :

```python
import requests

url = "https://jsonplaceholder.typicode.com/users/3"

# Envoyer la requête GET

# Afficher le code HTTP

# Vérifier les erreurs HTTP

# Convertir la réponse JSON

# Afficher les informations demandées
```

## 8. Indications

Pour envoyer une requête :

```python
response = requests.get(url, timeout=10)
```

Pour vérifier les erreurs HTTP :

```python
response.raise_for_status()
```

Pour convertir le JSON :

```python
user = response.json()
```

Pour accéder au nom :

```python
user["name"]
```

Pour accéder au nom de l'entreprise :

```python
user["company"]["name"]
```

Pour accéder à la ville :

```python
user["address"]["city"]
```

## 9. Résultat attendu

Le programme doit afficher :

- Le code de statut HTTP.
- Le nom de l'utilisateur.
- Son adresse e-mail.
- Son numéro de téléphone.
- Le nom de son entreprise.
- Sa ville.

L'utilisateur doit correspondre à l'identifiant 3.

## 10. Exécution

Depuis la racine du dépôt :

```bash
python 01-api-fundamentals/exercises/exercise_01.py
```

## 11. Erreurs fréquentes

| Erreur | Explication | Solution |
|---|---|---|
| `ModuleNotFoundError` | Requests n'est pas installé | Installer la bibliothèque |
| `Timeout` | Le serveur ne répond pas dans le délai prévu | Vérifier Internet |
| `HTTPError` | Le serveur retourne une erreur HTTP | Vérifier l'URL et le statut |
| `KeyError` | Une clé demandée n'existe pas | Vérifier la structure JSON |
| `JSONDecodeError` | La réponse n'est pas un JSON valide | Vérifier le contenu retourné |

## 12. Critères de validation

L'exercice est validé si :

- La requête GET est correctement exécutée.
- Le statut HTTP est affiché.
- Les erreurs HTTP sont vérifiées.
- La réponse est convertie en dictionnaire Python.
- Les cinq informations demandées sont correctement affichées.
- Le programme s'exécute sans erreur.

## 13. Pour aller plus loin

Consulter la documentation officielle :

- Requests : https://requests.readthedocs.io/en/latest/
- JSONPlaceholder : https://jsonplaceholder.typicode.com/

**Compétence acquise :** effectuer une première requête HTTP avec Python et exploiter une réponse JSON.