"""
TP 01 : Première communication avec une API REST.

Objectif :
- Envoyer une requête HTTP GET.
- Recevoir une réponse JSON.
- Extraire des informations.
"""

import requests

URL = "https://jsonplaceholder.typicode.com/users/1"


def main():
    response = requests.get(URL, timeout=10)

    print("Code HTTP :", response.status_code)

    response.raise_for_status()

    user = response.json()

    print("\nInformations utilisateur")
    print("Nom :", user["name"])
    print("Email :", user["email"])
    print("Ville :", user["address"]["city"])


if __name__ == "__main__":
    main()