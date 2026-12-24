# Module 01 — API Fundamentals with Python

## Objectif

Comprendre les mécanismes fondamentaux de communication entre applications à travers les API REST.

## Prérequis

- Python 3.10 ou supérieur
- Notions de programmation Python
- Connexion Internet
- Bibliothèque requests

## Installation

```bash
pip install requests
```

## Travaux pratiques

| Fichier | Compétence |
|---|---|
| 01_first_api.py | Première requête API |
| 02_json_manipulation.py | Manipulation JSON |
| 03_http_methods.py | Méthodes HTTP |
| 04_error_handling.py | Gestion des erreurs |
| exercises/exercise_01.py | Exercice pratique |

## API utilisée

JSONPlaceholder : https://jsonplaceholder.typicode.com/

Cette API publique permet de s'exercer à la consommation d'API REST.

## Compétences visées

À la fin du module, l'apprenant doit savoir :

- Consommer une API REST.
- Envoyer une requête HTTP.
- Interpréter une réponse HTTP.
- Manipuler les données JSON.
- Gérer les erreurs réseau et HTTP.

## Validation

Chaque exercice doit être exécuté, testé et compris avant de passer au module suivant.# Travaux pratiques — API Fundamentals

## 1. Présentation

Ces travaux pratiques permettent d'apprendre à consommer une API REST avec Python, à récupérer des données au format JSON et à les manipuler.

Les exercices utilisent l'API publique JSONPlaceholder, qui fournit des données fictives pour l'apprentissage.

- Site : https://jsonplaceholder.typicode.com/
- Aucune clé API n'est nécessaire.
- Une connexion Internet est nécessaire pour exécuter les exercices.

## 2. Prérequis

Avant de commencer, l'apprenant doit :

- Avoir installé Python.
- Avoir installé Git.
- Avoir cloné ce dépôt.
- Avoir installé la bibliothèque `requests`.
- Connaître les variables, les boucles, les listes et les dictionnaires Python.

Depuis la racine du projet, installer la bibliothèque :

```bash
pip install requests
```

Vérifier l'installation :

```bash
python -m pip show requests
```

## 3. Exercice 01 — Récupération d'un utilisateur

### Objectif

Apprendre à récupérer les informations d'un utilisateur depuis une API REST et à accéder aux données d'un dictionnaire JSON.

### Fichier à compléter

`exercise_01.py`

### URL de l'API

```text
https://jsonplaceholder.typicode.com/users/3
```

### Travail demandé

1. Importer la bibliothèque `requests`.
2. Envoyer une requête HTTP GET.
3. Définir un délai d'attente de 10 secondes.
4. Vérifier le statut de la réponse HTTP.
5. Convertir la réponse JSON en objet Python.
6. Afficher les informations suivantes :
   - Nom de l'utilisateur ;
   - Adresse e-mail ;
   - Numéro de téléphone ;
   - Nom de l'entreprise ;
   - Ville.

### Indications

Pour envoyer une requête GET :

```python
response = requests.get(url, timeout=10)
```

Pour vérifier les erreurs HTTP :

```python
response.raise_for_status()
```

Pour convertir la réponse JSON :

```python
user = response.json()
```

Pour accéder à une information imbriquée :

```python
user["company"]["name"]
```

### Exécution

Depuis la racine du projet :

```bash
python 01-api-fundamentals/exercises/exercise_01.py
```

### Résultat attendu

Le programme doit afficher les cinq informations demandées concernant l'utilisateur ayant l'identifiant 3.

---

## 4. Exercice 02 — Récupération et traitement de plusieurs utilisateurs

### Objectif

Apprendre à récupérer une collection de données depuis une API, à la parcourir et à exploiter des dictionnaires imbriqués.

### Fichier à compléter

`exercise_02.py`

### URL de l'API

```text
https://jsonplaceholder.typicode.com/users
```

Cette URL retourne une collection d'utilisateurs au format JSON.

### Travail demandé

1. Importer la bibliothèque `requests`.
2. Définir l'URL de l'API.
3. Envoyer une requête HTTP GET avec un délai d'attente de 10 secondes.
4. Afficher le code de statut HTTP.
5. Vérifier que la réponse ne contient pas d'erreur HTTP.
6. Convertir la réponse JSON en objet Python.
7. Afficher le nombre total d'utilisateurs.
8. Parcourir la liste des utilisateurs avec une boucle `for`.
9. Afficher pour chaque utilisateur :
   - Son nom ;
   - Son adresse e-mail ;
   - Son numéro de téléphone ;
   - Le nom de son entreprise ;
   - Sa ville.

### Code de départ

```python
import requests

url = "https://jsonplaceholder.typicode.com/users"

response = requests.get(url, timeout=10)

# Afficher le statut HTTP

# Vérifier les erreurs HTTP

# Convertir la réponse en objet Python

# Afficher le nombre total d'utilisateurs

# Parcourir les utilisateurs
```

### Indications

Afficher le statut HTTP :

```python
response.status_code
```

Vérifier les erreurs HTTP :

```python
response.raise_for_status()
```

Convertir la réponse JSON :

```python
users = response.json()
```

Compter les éléments d'une liste :

```python
len(users)
```

Parcourir une liste :

```python
for user in users:
    print(user["name"])
```

Accéder à des données imbriquées :

```python
user["company"]["name"]
user["address"]["city"]
```

### Exécution

Depuis la racine du projet :

```bash
python 01-api-fundamentals/exercises/exercise_02.py
```

### Résultat attendu

Le programme doit afficher le code HTTP `200`, le nombre total de `10` utilisateurs et les informations de chaque utilisateur.

### Critères de validation

- Le programme s'exécute sans erreur.
- Le statut HTTP est vérifié.
- Le JSON est correctement converti en liste Python.
- Les dix utilisateurs sont parcourus.
- Les informations demandées sont correctement affichées.
- Le code est lisible et organisé.

---

## 5. En cas d'erreur

| Erreur | Solution possible |
|---|---|
| `ModuleNotFoundError: No module named 'requests'` | Installer `requests` |
| `Timeout` | Vérifier la connexion Internet ou augmenter le délai d'attente |
| `HTTPError` | Vérifier l'URL et le code HTTP retourné |
| `KeyError` | Vérifier le nom de la clé dans les données JSON |
| `TypeError` | Vérifier la structure de la liste ou du dictionnaire |
| `FileNotFoundError` | Vérifier le répertoire depuis lequel le programme est exécuté |

## 6. Compétences développées

À la fin de ces exercices, l'apprenant doit être capable de :

- Consommer une API REST avec Python.
- Utiliser la méthode HTTP GET.
- Vérifier une réponse HTTP.
- Convertir des données JSON en objets Python.
- Manipuler des listes et des dictionnaires imbriqués.
- Parcourir et exploiter une collection de données.
- Identifier et corriger les erreurs courantes liées aux API.