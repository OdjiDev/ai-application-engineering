import requests

url = "https://jsonplaceholder.typicode.com/users"

response = requests.get(url, timeout=10)

# Vérifier le statut HTTP
print("Code HTTP :", response.status_code)

# Convertir la réponse en objet Python
users = response.json()

# Afficher le nombre total d'utilisateurs
print("Nombre total d'utilisateurs :", len(users))

# Parcourir les utilisateurs et afficher leurs informations
for user in users:
    print("\nInformations utilisateur")
    print("Nom :", user["name"])
    print("Email :", user["email"])
    print("Téléphone :", user["phone"])
    print("Entreprise :", user["company"]["name"])
    print("Ville :", user["address"]["city"])