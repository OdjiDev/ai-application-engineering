# Exercice 03 — Rechercher et filtrer des données provenant d'une API

## 1. Présentation

Dans les deux exercices précédents, nous avons appris à récupérer les données d'un utilisateur et à parcourir une collection d'utilisateurs.

Dans cet exercice, nous allons apprendre à sélectionner certaines données selon des critères précis.

Cette opération est appelée filtrage de données.

Nous utiliserons les structures de données Python pour effectuer une recherche par identifiant et sélectionner les utilisateurs dont l'adresse e-mail se termine par `.biz`.

**Niveau :** Débutant à intermédiaire

**Module :** API Fundamentals

**Fichier Python associé :** `exercise_03.py`

## 2. Objectifs pédagogiques

À la fin de cet exercice, l'apprenant doit être capable de :

- Récupérer une collection de données depuis une API.
- Rechercher un élément selon une condition.
- Utiliser une instruction conditionnelle `if`.
- Comprendre la différence entre indice et identifiant.
- Tester la terminaison d'une chaîne de caractères.
- Créer une nouvelle liste à partir d'une liste existante.
- Utiliser `append()` pour ajouter un élément.
- Compter les éléments d'une liste filtrée.

## 3. Prérequis

L'apprenant doit :

- Avoir réalisé les exercices 01 et 02.
- Connaître les variables Python.
- Savoir manipuler les listes et les dictionnaires.
- Comprendre les boucles `for`.
- Connaître les conditions `if`.
- Avoir installé la bibliothèque `requests`.

## 4. Environnement technique

| Outil | Utilisation |
|---|---|
| Python | Langage de programmation |
| Requests | Communication HTTP |
| JSONPlaceholder | API de démonstration |
| VS Code | Éditeur recommandé |

Aucune nouvelle bibliothèque n'est nécessaire.

## 5. Notions théoriques

### 5.1. Qu'est-ce que le filtrage de données ?

Le filtrage consiste à sélectionner certains éléments d'une collection en fonction d'une ou plusieurs conditions.

Exemple :

Nous disposons de cinq utilisateurs, mais nous voulons uniquement conserver ceux dont l'adresse e-mail se termine par `.biz`.

Nous devons parcourir la liste et tester chaque adresse e-mail.

### 5.2. Utiliser une condition if

Une condition `if` permet d'exécuter une instruction uniquement lorsque la condition est vraie.

```python
age = 25

if age >= 18:
    print("Majeur")
```

Dans notre exercice, nous utiliserons cette logique pour identifier un utilisateur.

### 5.3. Rechercher par identifiant

Un utilisateur possède un identifiant :

```python
user["id"]
```

Pour rechercher l'utilisateur dont l'identifiant est 3 :

```python
if user["id"] == 3:
    print(user["name"])
```

**Attention :** l'identifiant n'est pas nécessairement égal à la position de l'élément dans la liste.

Par exemple :

```python
users[2]
```

désigne le troisième élément de la liste, tandis que :

```python
user["id"] == 3
```

teste la valeur de l'identifiant de l'utilisateur.

### 5.4. Tester la terminaison d'une chaîne

La méthode `endswith()` permet de vérifier si une chaîne se termine par un texte donné.

Exemple :

```python
email = "contact@example.biz"

print(email.endswith(".biz"))
```

Résultat :

```text
True
```

Si l'adresse ne se termine pas par `.biz`, le résultat est `False`.

### 5.5. Créer une liste filtrée

Nous pouvons créer une liste vide :

```python
filtered_users = []
```

Puis ajouter les utilisateurs qui respectent notre condition :

```python
filtered_users.append(user)
```

La liste finale ne contiendra que les utilisateurs sélectionnés.

## 6. Travail demandé

Utiliser l'API JSONPlaceholder pour récupérer les utilisateurs et effectuer deux opérations.

### URL de l'API

```text
https://jsonplaceholder.typicode.com/users
```

### Première opération : recherche par identifiant

Rechercher l'utilisateur dont l'identifiant est égal à 3.

Afficher :

- Son nom.
- Son adresse e-mail.
- Sa ville.

### Deuxième opération : filtrage par adresse e-mail

Sélectionner tous les utilisateurs dont l'adresse e-mail se termine par `.biz`.

Afficher :

- Le nom de chaque utilisateur sélectionné.
- Son adresse e-mail.
- Le nombre total d'utilisateurs correspondant au critère.

## 7. Code de départ

Dans `exercise_03.py` :

```python
import requests

url = "https://jsonplaceholder.typicode.com/users"

response = requests.get(url, timeout=10)

# Vérifier le statut HTTP

# Convertir la réponse JSON

# Rechercher l'utilisateur ayant l'identifiant 3

# Afficher ses informations

# Créer une liste vide pour les utilisateurs filtrés

# Parcourir les utilisateurs

# Vérifier si l'adresse e-mail se termine par .biz

# Ajouter les utilisateurs correspondants à la liste

# Afficher les utilisateurs filtrés

# Afficher le nombre d'utilisateurs filtrés
```

## 8. Indications progressives

### Indication 1 — Rechercher un utilisateur

Utiliser une boucle `for` pour parcourir les utilisateurs.

Tester ensuite la condition :

```python
user["id"] == 3
```

### Indication 2 — Accéder aux informations

Pour afficher les informations :

```python
user["name"]
user["email"]
user["address"]["city"]
```

### Indication 3 — Filtrer les adresses e-mail

Récupérer l'adresse e-mail :

```python
email = user["email"]
```

Tester sa terminaison :

```python
email.endswith(".biz")
```

### Indication 4 — Constituer la liste filtrée

Créer une liste vide, puis utiliser `append()` pour ajouter les utilisateurs qui respectent la condition.

### Indication 5 — Compter les résultats

Utiliser :

```python
len(filtered_users)
```

## 9. Résultat attendu

Le programme doit produire deux résultats distincts :

**Résultat A :** les informations de l'utilisateur dont l'identifiant est 3.

**Résultat B :** la liste des utilisateurs dont l'adresse e-mail se termine par `.biz`, ainsi que le nombre d'utilisateurs correspondants.

Le nombre exact doit être déterminé par le programme à partir des données réellement retournées par l'API.

## 10. Exécution

Depuis la racine du dépôt :

```bash
python 01-api-fundamentals/exercises/exercise_03.py
```

## 11. Erreurs fréquentes

| Erreur | Explication | Solution |
|---|---|---|
| `KeyError` | Clé inexistante | Vérifier la structure du dictionnaire |
| `AttributeError` | Méthode appelée sur un mauvais type | Vérifier que l'e-mail est une chaîne |
| `TypeError` | Mauvaise utilisation d'une structure | Vérifier les types de données |
| Mauvais résultat de recherche | Confusion entre indice et identifiant | Utiliser `user["id"]` |
| Liste filtrée vide | Condition incorrecte ou aucune correspondance | Vérifier le critère de filtrage |

## 12. Critères de validation

- La requête HTTP fonctionne.
- Les erreurs HTTP sont vérifiées.
- L'utilisateur ayant l'identifiant 3 est correctement recherché.
- Les informations demandées sont affichées.
- Le filtrage des adresses `.biz` fonctionne.
- Une nouvelle liste contient uniquement les utilisateurs correspondants.
- Le nombre de résultats est correctement calculé.
- Le programme s'exécute sans erreur.

## 13. Pour aller plus loin

Documentation :

- Python — Conditions : https://docs.python.org/3/tutorial/controlflow.html
- Python — Boucles : https://docs.python.org/3/tutorial/controlflow.html#for-statements
- Python — Listes : https://docs.python.org/3/tutorial/datastructures.html
- Python — Méthodes des chaînes : https://docs.python.org/3/library/stdtypes.html#string-methods

**Compétence acquise :** rechercher, sélectionner et filtrer des données provenant d'une API REST avec Python.