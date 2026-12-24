
import requests

url = "https://jsonplaceholder.typicode.com/users"

response = requests.get(url, timeout=10)

# Vérifier le statut HTTP
print("Code HTTP :", response.status_code)

# Vérifier si la requête a réussi
response.raise_for_status()

# Convertir la réponse JSON en objet Python
users = response.json()

# Afficher le nombre total d'utilisateurs
print("Nombre total d'utilisateurs :", len(users))

# Rechercher l'utilisateur ayant l'identifiant 3
user_found = None

for user in users:
    if user["id"] == 3:
        user_found = user
        break

# Afficher ses informations
if user_found is not None:
    print("\nUtilisateur ayant l'identifiant 3")
    print("Nom :", user_found["name"])
    print("Email :", user_found["email"])
    print("Téléphone :", user_found["phone"])
    print("Ville :", user_found["address"]["city"])
else:
    print("\nUtilisateur introuvable.")

# Filtrer les utilisateurs dont l'email se termine par .biz
filtered_users = []

for user in users:
    if user["email"].endswith(".biz"):
        filtered_users.append(user)

# Afficher les utilisateurs filtrés
print("\nUtilisateurs dont l'email se termine par .biz :")

for user in filtered_users:
    print("\nNom :", user["name"])
    print("Email :", user["email"])
    print("Téléphone :", user["phone"])

# Afficher le nombre d'utilisateurs filtrés
print("\nNombre d'utilisateurs filtrés :", len(filtered_users))
